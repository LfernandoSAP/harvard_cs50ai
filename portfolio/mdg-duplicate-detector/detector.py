"""
MDG Duplicate Detector
=======================
Detects likely duplicate Business Partner master data records, inspired by a
real duplicate pair found in SAP's MDG100 training system (Claire Cooper,
IDs 1000013/1000014 - identical name and address, conflicting title/sex).

Unlike a black-box ML classifier, every duplicate score is broken down into
its contributing fields, so a data steward can see exactly why two records
were flagged - the same explainability principle used across this course's
knowledge-representation projects (Knights, Crossword).

Usage:
    python detector.py data/business_partners.csv
    python detector.py data/business_partners.csv --ground-truth data/ground_truth_pairs.csv
"""

import argparse
import csv
import sys
from itertools import combinations

THRESHOLD = 0.82

NAME_WEIGHT = 0.40
STREET_WEIGHT = 0.30
CITY_WEIGHT = 0.15
POSTAL_WEIGHT = 0.15
CORROBORATION_BONUS = 0.10


def load_records(filename):
    """Load business partner records from a CSV file into a list of dicts."""
    with open(filename, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def normalize(text):
    """Lowercase and strip a field for comparison purposes."""
    return (text or "").strip().lower()


def full_name(record):
    return f"{record['first_name']} {record['last_name']}"


def jaro_similarity(s1, s2):
    """Compute the Jaro similarity between two strings (0 to 1)."""
    if s1 == s2:
        return 1.0
    len1, len2 = len(s1), len(s2)
    if len1 == 0 or len2 == 0:
        return 0.0

    match_distance = max(len1, len2) // 2 - 1
    matches = 0
    transpositions = 0
    s1_flags = [False] * len1
    s2_flags = [False] * len2

    for i, c1 in enumerate(s1):
        start = max(0, i - match_distance)
        end = min(i + match_distance + 1, len2)
        for j in range(start, end):
            if not s2_flags[j] and s1[i] == s2[j]:
                s1_flags[i] = True
                s2_flags[j] = True
                matches += 1
                break

    if matches == 0:
        return 0.0

    s1_matches = [s1[i] for i in range(len1) if s1_flags[i]]
    s2_matches = [s2[j] for j in range(len2) if s2_flags[j]]
    transpositions = sum(
        1 for a, b in zip(s1_matches, s2_matches) if a != b
    ) // 2

    m = matches
    return (
        m / len1 + m / len2 + (m - transpositions) / m
    ) / 3.0


def jaro_winkler_similarity(s1, s2, prefix_scale=0.1):
    """Compute the Jaro-Winkler similarity between two strings (0 to 1)."""
    jaro_sim = jaro_similarity(s1, s2)

    prefix_length = 0
    for c1, c2 in zip(s1, s2):
        if c1 != c2:
            break
        prefix_length += 1
        if prefix_length == 4:
            break

    return jaro_sim + prefix_length * prefix_scale * (1 - jaro_sim)


def pair_features(a, b):
    """Compute similarity features between two business partner records."""
    name_sim = jaro_winkler_similarity(
        normalize(full_name(a)), normalize(full_name(b))
    )
    street_sim = jaro_winkler_similarity(
        normalize(a["street"]), normalize(b["street"])
    )
    city_match = 1.0 if normalize(a["city"]) == normalize(b["city"]) else 0.0
    postal_match = 1.0 if a["postal_code"] == b["postal_code"] else 0.0

    email_a, email_b = normalize(a["email"]), normalize(b["email"])
    phone_a, phone_b = normalize(a["phone"]), normalize(b["phone"])
    corroborated = bool(
        (email_a and email_a == email_b) or (phone_a and phone_a == phone_b)
    )

    return {
        "name_sim": name_sim,
        "street_sim": street_sim,
        "city_match": city_match,
        "postal_match": postal_match,
        "corroborated": corroborated,
        "sex_conflict": a["sex"] != b["sex"] and a["sex"] and b["sex"],
        "title_conflict": a["title"] != b["title"] and a["title"] and b["title"],
    }


def duplicate_score(features):
    """Combine similarity features into a single duplicate-likelihood score."""
    score = (
        NAME_WEIGHT * features["name_sim"]
        + STREET_WEIGHT * features["street_sim"]
        + CITY_WEIGHT * features["city_match"]
        + POSTAL_WEIGHT * features["postal_match"]
    )
    if features["corroborated"]:
        score += CORROBORATION_BONUS
    return min(score, 1.0)


def explain(a, b, features, score):
    """Produce a human-readable explanation for a duplicate score."""
    lines = [
        f"{a['id']} ({full_name(a)}) <-> {b['id']} ({full_name(b)}): "
        f"score={score:.2f}"
    ]
    lines.append(f"  - name similarity:   {features['name_sim']:.2f}")
    lines.append(f"  - street similarity: {features['street_sim']:.2f}")
    lines.append(
        f"  - city match:        {'yes' if features['city_match'] else 'no'}"
    )
    lines.append(
        f"  - postal code match: {'yes' if features['postal_match'] else 'no'}"
    )
    if features["corroborated"]:
        lines.append("  - corroborated by matching phone/email")
    if features["sex_conflict"] or features["title_conflict"]:
        lines.append(
            "  - WARNING: conflicting sex/title fields - review manually "
            "before merging (possible data entry error in one record)"
        )
    return "\n".join(lines)


def find_duplicates(records, threshold=THRESHOLD):
    """Return a list of (record_a, record_b, features, score) above threshold."""
    candidates = []
    for a, b in combinations(records, 2):
        features = pair_features(a, b)
        score = duplicate_score(features)
        if score >= threshold:
            candidates.append((a, b, features, score))
    return candidates


def evaluate(records, ground_truth_path, threshold=THRESHOLD):
    """
    Evaluate detector performance against a labeled ground truth file,
    reporting sensitivity (true positive rate) and specificity
    (true negative rate), mirroring the evaluation approach used in the
    Shopping project.
    """
    by_id = {record["id"]: record for record in records}
    with open(ground_truth_path, newline="", encoding="utf-8") as f:
        pairs = list(csv.DictReader(f))

    true_positives = true_negatives = false_positives = false_negatives = 0

    for pair in pairs:
        a, b = by_id[pair["id_a"]], by_id[pair["id_b"]]
        actual = pair["is_duplicate"] == "1"
        score = duplicate_score(pair_features(a, b))
        predicted = score >= threshold

        if actual and predicted:
            true_positives += 1
        elif actual and not predicted:
            false_negatives += 1
        elif not actual and predicted:
            false_positives += 1
        else:
            true_negatives += 1

    positives = true_positives + false_negatives
    negatives = true_negatives + false_positives
    sensitivity = true_positives / positives if positives else 0.0
    specificity = true_negatives / negatives if negatives else 0.0

    print(f"Evaluated {len(pairs)} labeled pairs at threshold {threshold:.2f}")
    print(f"True Positives:  {true_positives}")
    print(f"False Negatives: {false_negatives}")
    print(f"True Negatives:  {true_negatives}")
    print(f"False Positives: {false_positives}")
    print(f"Sensitivity (recall on real duplicates): {100 * sensitivity:.2f}%")
    print(f"Specificity (recall on real distincts):  {100 * specificity:.2f}%")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data", help="CSV file of business partner records")
    parser.add_argument(
        "--ground-truth", help="CSV file of labeled pairs to evaluate against"
    )
    parser.add_argument(
        "--threshold", type=float, default=THRESHOLD,
        help="minimum score to flag a pair as a likely duplicate"
    )
    args = parser.parse_args()

    records = load_records(args.data)

    if args.ground_truth:
        evaluate(records, args.ground_truth, args.threshold)
        return

    candidates = find_duplicates(records, args.threshold)
    if not candidates:
        print("No likely duplicates found.")
        return

    print(f"Found {len(candidates)} likely duplicate pair(s):\n")
    for a, b, features, score in sorted(candidates, key=lambda c: -c[3]):
        print(explain(a, b, features, score))
        print()


if __name__ == "__main__":
    main()
