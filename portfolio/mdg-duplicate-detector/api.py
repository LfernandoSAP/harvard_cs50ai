"""
REST API wrapper around detector.py, designed to be deployed as a standalone
microservice on SAP BTP (Cloud Foundry or Kyma) and consumed from an MDG-side
extension - for example, a BAdI or a side-by-side UI extension that calls
this service when a "Create Cleansing Case" action is triggered, suggesting
likely duplicates before a data steward commits to a manual cleansing case.

Run locally:
    pip install -r requirements.txt
    uvicorn api:app --reload

Then open http://127.0.0.1:8000/docs for interactive API documentation.
"""

from typing import List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

from detector import THRESHOLD, duplicate_score, pair_features

app = FastAPI(
    title="MDG Duplicate Detector API",
    description=(
        "Explainable duplicate detection for SAP MDG Business Partner "
        "master data."
    ),
    version="1.0.0",
)


class BusinessPartner(BaseModel):
    id: str
    title: str = ""
    first_name: str = ""
    last_name: str = ""
    sex: str = ""
    street: str = ""
    postal_code: str = ""
    city: str = ""
    country: str = ""
    region: str = ""
    phone: str = ""
    email: str = ""


class CheckPairRequest(BaseModel):
    a: BusinessPartner
    b: BusinessPartner
    threshold: float = THRESHOLD


class DuplicateResult(BaseModel):
    id_a: str
    id_b: str
    score: float
    is_duplicate: bool
    name_similarity: float
    street_similarity: float
    city_match: bool
    postal_code_match: bool
    corroborated: bool
    warnings: List[str]


class ScanRequest(BaseModel):
    records: List[BusinessPartner]
    threshold: float = THRESHOLD


class ScanResponse(BaseModel):
    candidates: List[DuplicateResult]


def build_result(a: BusinessPartner, b: BusinessPartner, threshold: float) -> DuplicateResult:
    features = pair_features(a.model_dump(), b.model_dump())
    score = duplicate_score(features)

    warnings = []
    if features["sex_conflict"] or features["title_conflict"]:
        warnings.append(
            "Conflicting sex/title fields - review manually before "
            "merging (possible data entry error in one record)."
        )

    return DuplicateResult(
        id_a=a.id,
        id_b=b.id,
        score=round(score, 4),
        is_duplicate=score >= threshold,
        name_similarity=round(features["name_sim"], 4),
        street_similarity=round(features["street_sim"], 4),
        city_match=bool(features["city_match"]),
        postal_code_match=bool(features["postal_match"]),
        corroborated=features["corroborated"],
        warnings=warnings,
    )


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/v1/duplicates/check", response_model=DuplicateResult)
def check_pair(request: CheckPairRequest):
    """Score a single pair of Business Partner records."""
    return build_result(request.a, request.b, request.threshold)


@app.post("/v1/duplicates/scan", response_model=ScanResponse)
def scan(request: ScanRequest):
    """
    Score every pair within a batch of Business Partner records and return
    only the pairs at or above the threshold - intended to be called with a
    new/staged record plus a shortlist of existing candidates (for example,
    records sharing the same postal code), not an entire master data table.
    """
    candidates = []
    records = request.records
    for i in range(len(records)):
        for j in range(i + 1, len(records)):
            result = build_result(records[i], records[j], request.threshold)
            if result.is_duplicate:
                candidates.append(result)

    candidates.sort(key=lambda c: -c.score)
    return ScanResponse(candidates=candidates)
