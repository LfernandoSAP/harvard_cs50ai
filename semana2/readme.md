projeto1 = PageRank
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para classificar páginas da web por importância.

$ python pagerank.py corpus0
PageRank Results from Sampling (n = 10000)
  1.html: 0.2223
  2.html: 0.4303
  3.html: 0.2145
  4.html: 0.1329
PageRank Results from Iteration
  1.html: 0.2202
  2.html: 0.4289
  3.html: 0.2202
  4.html: 0.1307
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Quando mecanismos de busca como o Google exibem resultados de pesquisa, eles o fazem colocando as páginas mais "importantes" e de maior qualidade em posições mais altas nos resultados do que as páginas menos importantes. Mas como o mecanismo de busca sabe quais páginas são mais importantes do que outras?

Uma heurística possível seria considerar uma página "importante" como aquela que recebe links de muitas outras páginas, visto que é razoável imaginar que mais sites linkarão para uma página de alta qualidade do que para uma de baixa qualidade. Poderíamos, portanto, imaginar um sistema em que cada página recebe uma classificação de acordo com o número de links que recebe de outras páginas, e classificações mais altas sinalizariam maior importância.

Mas essa definição não é perfeita: se alguém quiser fazer com que sua página pareça mais importante, então, sob esse sistema, essa pessoa poderia simplesmente criar muitas outras páginas que tenham links para a página desejada, inflando artificialmente sua classificação.

Por esse motivo, o algoritmo PageRank foi criado pelos cofundadores do Google (incluindo Larry Page, que dá nome ao algoritmo). No algoritmo PageRank, um site é considerado mais importante se for referenciado por outros sites importantes, e links de sites menos importantes têm seu peso reduzido. Essa definição parece um pouco circular, mas existem diversas estratégias para calcular essas classificações.

Modelo de surfista aleatório
Uma maneira de pensar sobre o PageRank é com o modelo do navegante aleatório, que considera o comportamento de um navegante hipotético na internet que clica em links aleatoriamente. Considere o conjunto de páginas da web abaixo, onde uma seta entre duas páginas indica um link de uma página para outra.

Conjunto de páginas web

O modelo do navegante aleatório imagina um navegante que inicia sua navegação em uma página da web escolhida aleatoriamente e, em seguida, seleciona aleatoriamente os links que deseja seguir. Se o navegante estiver na página 2, por exemplo, ele escolherá aleatoriamente entre a página 1 e a página 3 para visitar em seguida (links duplicados na mesma página são tratados como um único link, e links de uma página para ela mesma são ignorados). Se ele escolher a página 3, o navegante escolherá aleatoriamente entre a página 2 e a página 4 para visitar em seguida.

O PageRank de uma página, portanto, pode ser descrito como a probabilidade de um usuário aleatório estar nessa página em um determinado momento. Afinal, se houver mais links para uma página específica, é mais provável que um usuário aleatório acabe acessando-a. Além disso, um link de um site mais importante tem maior probabilidade de ser clicado do que um link de um site menos importante que recebe menos links, portanto, este modelo também pondera os links por sua importância.

Uma maneira de interpretar esse modelo é como uma Cadeia de Markov, onde cada página representa um estado e cada página possui um modelo de transição que escolhe aleatoriamente entre suas conexões. A cada passo de tempo, o estado muda para uma das páginas conectadas pelo estado atual.

Ao amostrar estados aleatoriamente da Cadeia de Markov, podemos obter uma estimativa do PageRank de cada página. Podemos começar escolhendo uma página aleatoriamente e, em seguida, seguir links aleatoriamente, registrando quantas vezes visitamos cada página. Depois de coletarmos todas as nossas amostras (com base em um número que escolhemos antecipadamente), a proporção de tempo que passamos em cada página pode ser uma estimativa do PageRank dessa página.

No entanto, essa definição de PageRank se mostra um pouco problemática se considerarmos uma rede de páginas como a abaixo.

Conjunto desconexo de páginas web

Imagine que começássemos aleatoriamente a acessar a página 5. Não teríamos outra opção senão ir para a página 6, e depois para a página 5 novamente, e assim por diante. Chegaríamos a uma estimativa de 0,5 para o PageRank das páginas 5 e 6, e uma estimativa de 0 para o PageRank de todas as páginas restantes, já que passaríamos todo o nosso tempo nas páginas 5 e 6 e não visitaríamos nenhuma das outras páginas.

Para garantir que sempre possamos chegar a outro lugar no conjunto de páginas da web, introduziremos um fator de amortecimento em nosso modelo d. Com probabilidade d(onde dgeralmente é definido em torno de 0.85), o usuário aleatório escolherá um dos links na página atual aleatoriamente. Caso contrário (com probabilidade 1 - d), o usuário aleatório escolherá uma página aleatoriamente dentre todas as páginas do conjunto (incluindo aquela em que está atualmente).

Nosso navegador aleatório começa escolhendo uma página aleatoriamente e, em seguida, para cada amostra adicional que desejamos gerar, escolhe um link da página atual aleatoriamente com probabilidade de escolhe qualquer página aleatoriamente com probabilidade 1 - d. Se registrarmos quantas vezes cada página apareceu como amostra, podemos considerar a proporção de estados presentes em uma determinada página como seu PageRank.

Algoritmo Iterativo
Também podemos definir o PageRank de uma página usando uma expressão matemática recursiva. Seja PR(p)o PageRank de uma determinada página p: a probabilidade de um internauta aleatório chegar a essa página. Como definimos PR(p)? Bem, sabemos que existem duas maneiras pelas quais um internauta aleatório pode chegar à página:

Com probabilidade 1 - d, o surfista escolheu uma página aleatoriamente e acabou na página p.
Com probabilidade d, o internauta seguiu um link de uma página ipara outra p.
A primeira condição é bastante simples de expressar matematicamente: ela é 1 - ddividida por N, onde Né o número total de páginas em todo o corpus. Isso ocorre porque a 1 - dprobabilidade de escolher uma página aleatoriamente é dividida igualmente entre todas Nas páginas possíveis.

Para a segunda condição, precisamos considerar cada página possível ique tenha um link para a página p. Para cada uma dessas páginas de entrada, seja NumLinks(i)o número de links na página i. Cada página ique tem um link para ppossui seu próprio PageRank, PR(i), representando a probabilidade de estarmos na página iem um dado momento. E como, a partir da página , inavegamos para qualquer um dos links dessa página com igual probabilidade, dividimos PR(i)pelo número de links NumLinks(i)para obter a probabilidade de estarmos na página ie termos escolhido o link para a página p.

Isso nos dá a seguinte definição para o PageRank de uma página p.

Fórmula do PageRank

Nesta fórmula, dé o fator de amortecimento, Né o número total de páginas no corpus, iabrange todas as páginas que têm links para a página p, e NumLinks(i)é o número de links presentes na página i.

Como calcularíamos os valores de PageRank para cada página, então? Podemos fazer isso por meio de iteração: comece assumindo que o PageRank de cada página é igual a 1 1 / N(ou seja, a probabilidade de cada página ser igual a 1 é a mesma). Em seguida, use a fórmula acima para calcular novos valores de PageRank para cada página, com base nos valores de PageRank anteriores. Se continuarmos repetindo esse processo, calculando um novo conjunto de valores de PageRank para cada página com base no conjunto anterior, eventualmente os valores de PageRank convergirão (ou seja, não mudarão mais do que um pequeno limite a cada iteração).

Neste projeto, você implementará ambas as abordagens para calcular o PageRank: calculando-o por amostragem de páginas a partir de um navegador aleatório de Cadeia de Markov e aplicando iterativamente a fórmula do PageRank.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/2/pagerank.zip e descompacte-o.
Entendimento
Abra o arquivo pagerank.py. Observe primeiro a definição de duas constantes no início do arquivo: ` DAMPINGdamping factor` representa o fator de amortecimento e está inicialmente definido como 0.850. SAMPLES`samples` representa o número de amostras que usaremos para estimar o PageRank usando o método de amostragem, inicialmente definido como 10.000 amostras.

Agora, observe a mainfunção. Ela espera um argumento de linha de comando, que será o nome de um diretório contendo um conjunto de páginas da web para as quais desejamos calcular o PageRank. A crawlfunção recebe esse diretório, analisa todos os arquivos HTML presentes nele e retorna um dicionário representando o conjunto de páginas. As chaves desse dicionário representam páginas (por exemplo, `page1` "2.html"), e os valores do dicionário são um conjunto de todas as páginas referenciadas pela chave (por exemplo, `page2` {"1.html", "3.html"}).

A mainfunção então chama a sample_pagerankfunção, cujo objetivo é estimar o PageRank de cada página por amostragem. A função recebe como argumentos o conjunto de páginas gerado por crawl, bem como o fator de amortecimento e o número de amostras a serem usadas. Em última análise, sample_pagerankdeve retornar um dicionário onde as chaves são os nomes de cada página e os valores são os PageRank estimados de cada página (um número entre 0 e 1).

A mainfunção também chama a iterate_pagerankfunção que calculará o PageRank para cada página, mas usando o método de fórmula iterativa em vez de amostragem. Espera-se que o valor de retorno esteja no mesmo formato e que a saída dessas duas funções seja semelhante quando se utiliza o mesmo conjunto de dados!

Especificação
Muitos alunos têm tido problemas com os corretores automáticos nesta tarefa devido à forma como seus dicionários são construídos (ou seja, incorretamente ). É imprescindível que você leia esta especificação atentamente e implemente seus requisitos exatamente .

Conclua a implementação de transition_model, sample_pagerank, e iterate_pagerank.

A transition_modelfunção deve retornar um dicionário representando a distribuição de probabilidade sobre qual página um internauta aleatório visitaria em seguida, dado um conjunto de páginas, a página atual e um fator de amortecimento.

A função aceita três argumentos: corpus, page, e damping_factor.
Este corpusé um dicionário Python que mapeia o nome de uma página para um conjunto de todas as páginas referenciadas por essa página.
Esta pageé uma string que representa em qual página o usuário aleatório está atualmente.
Este damping_factoré um número de ponto flutuante que representa o fator de amortecimento a ser usado na geração das probabilidades.
O valor retornado pela função deve ser um dicionário Python com uma chave para cada página do corpus. Cada chave deve ser mapeada para um valor que representa a probabilidade de um usuário aleatório escolher essa página em seguida. Os valores nessa distribuição de probabilidade retornada devem somar 1.
Com probabilidade damping_factor, o internauta aleatório deve escolher aleatoriamente um dos links pagecom igual probabilidade.
Com probabilidade 1 - damping_factor, o usuário aleatório deve escolher aleatoriamente uma de todas as páginas do conjunto de dados com igual probabilidade.
Por exemplo, se o corpusfosse {"1.html": {"2.html", "3.html"}, "2.html": {"3.html"}, "3.html": {"2.html"}}, o pagefosse "1.html", e o damping_factorfosse 0.85, então a saída de transition_modeldeveria ser {"1.html": 0.05, "2.html": 0.475, "3.html": 0.475}. Isso ocorre porque, com probabilidade 0.85, escolhemos aleatoriamente ir da página 1 para a página 2 ou para a página 3 (portanto, cada página 2 ou página 3 tem probabilidade 0.425de começar), mas cada página recebe um adicional 0.05porque, com probabilidade , 0.15escolhemos aleatoriamente entre todas as três páginas.
Se pagenão houver links externos, então transition_modeldeve retornar uma distribuição de probabilidade que escolha aleatoriamente entre todas as páginas com igual probabilidade. (Em outras palavras, se uma página não tiver links, podemos assumir que ela tem links para todas as páginas do corpus, incluindo ela mesma.)
A sample_pagerankfunção deve aceitar um conjunto de páginas web, um fator de amortecimento e um número de amostras, e retornar uma estimativa do PageRank para cada página.

A função aceita três argumentos: corpus, a damping_factore n.
Este corpusé um dicionário Python que mapeia o nome de uma página para um conjunto de todas as páginas referenciadas por essa página.
Este damping_factoré um número de ponto flutuante que representa o fator de amortecimento a ser usado pelo modelo de transição.
né um número inteiro que representa a quantidade de amostras que devem ser geradas para estimar os valores do PageRank.
O valor retornado pela função deve ser um dicionário Python com uma chave para cada página do corpus. Cada chave deve ser mapeada para um valor que representa o PageRank estimado daquela página (ou seja, a proporção de todas as amostras que correspondem àquela página). Os valores neste dicionário devem somar 1.
A primeira amostra deve ser gerada escolhendo-se aleatoriamente uma página.
Para cada uma das amostras restantes, a próxima amostra deve ser gerada a partir da amostra anterior, com base no modelo de transição da amostra anterior.
Provavelmente você desejará passar a amostra anterior para sua transition_modelfunção, juntamente com o valor de `x` corpuse o valor de `y` damping_factor, para obter as probabilidades da próxima amostra.
Por exemplo, se as probabilidades de transição forem {"1.html": 0.05, "2.html": 0.475, "3.html": 0.475}, então em 5% das vezes a próxima amostra gerada deverá ser "1.html", em 47,5% das vezes a próxima amostra gerada deverá ser "2.html"e em 47,5% das vezes a próxima amostra gerada deverá ser "3.html".
Você pode presumir que nserá pelo menos 1.
A iterate_pagerankfunção deve aceitar um conjunto de páginas web e um fator de amortecimento, calcular os PageRanks com base na fórmula de iteração descrita acima e retornar o PageRank de cada página com precisão de até 0.001.

A função aceita dois argumentos: corpuse damping_factor.
Este corpusé um dicionário Python que mapeia o nome de uma página para um conjunto de todas as páginas referenciadas por essa página.
Este damping_factoré um número de ponto flutuante que representa o fator de amortecimento a ser usado na fórmula do PageRank.
O valor retornado pela função deve ser um dicionário Python com uma chave para cada página do corpus. Cada chave deve ser mapeada para um valor que representa o PageRank daquela página. Os valores neste dicionário devem somar 1.
A função deve começar atribuindo a cada página uma classificação de 1 / N, onde Né o número total de páginas no corpus.
A função deve então calcular repetidamente novos valores de classificação com base em todos os valores de classificação atuais, de acordo com a fórmula do PageRank na seção "Contexto" (ou seja, calcular o PageRank de uma página com base nos PageRanks de todas as páginas que têm links para ela).
Uma página que não possui nenhum link deve ser interpretada como tendo um link para cada página do corpus (incluindo ela mesma).
Esse processo deve se repetir até que nenhum valor de PageRank mude em mais do que a diferença 0.001entre os valores de classificação atuais e os novos valores de classificação.
Você não deve modificar nada pagerank.pyalém das três funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar `python3` numpyou `python4` pandas, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros.

Dicas
Você pode achar as funções do módulo do Python randomúteis para tomar decisões pseudoaleatórias.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/pagerank
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 pagerank.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/pagerank
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/pagerank.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)

projeto2 = Hereditariedade

A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para avaliar a probabilidade de uma pessoa possuir uma determinada característica genética.

$ python heredity.py data/family0.csv
Harry:
  Gene:
    2: 0.0092
    1: 0.4557
    0: 0.5351
  Trait:
    True: 0.2665
    False: 0.7335
James:
  Gene:
    2: 0.1976
    1: 0.5106
    0: 0.2918
  Trait:
    True: 1.0000
    False: 0.0000
Lily:
  Gene:
    2: 0.0036
    1: 0.0136
    0: 0.9827
  Trait:
    True: 0.0000
    False: 1.0000
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
As versões mutantes do gene GJB2 são uma das principais causas de deficiência auditiva em recém-nascidos. Cada pessoa carrega duas versões do gene, portanto, cada pessoa tem o potencial de possuir 0, 1 ou 2 cópias da versão do GJB2 responsável pela deficiência auditiva. No entanto, a menos que a pessoa se submeta a um teste genético, não é tão fácil saber quantas cópias do GJB2 mutante ela possui. Trata-se de um "estado oculto": uma informação que tem um efeito que podemos observar (deficiência auditiva), mas que não necessariamente conhecemos diretamente. Afinal, algumas pessoas podem ter 1 ou 2 cópias do GJB2 mutante, mas não apresentar deficiência auditiva, enquanto outras podem não ter nenhuma cópia do GJB2 mutante e ainda assim apresentar deficiência auditiva.

Cada criança herda uma cópia do gene GJB2 de cada um de seus pais. Se um dos pais tiver duas cópias do gene mutado, ele transmitirá o gene mutado para o filho; se um dos pais não tiver nenhuma cópia do gene mutado, ele não transmitirá o gene mutado para o filho; e se um dos pais tiver uma cópia do gene mutado, o gene será transmitido para o filho com probabilidade de 0,5. Após a transmissão, porém, o gene tem alguma probabilidade de sofrer mutações adicionais: passando de uma versão do gene que causa deficiência auditiva para uma versão que não causa, ou vice-versa.

Podemos tentar modelar todas essas relações formando uma Rede Bayesiana com todas as variáveis ​​relevantes, como a mostrada abaixo, que considera uma família composta por dois pais e um único filho.

Rede Bayesiana para características genéticas

Cada pessoa na família possui uma Genevariável aleatória que representa quantas cópias de um determinado gene (por exemplo, a versão do gene GJB2 responsável pela deficiência auditiva) ela tem: um valor que pode ser 0, 1 ou 2. Cada pessoa na família também possui uma Traitvariável aleatória, que é verdadeira yesou falsa, nodependendo se essa pessoa expressa uma característica (por exemplo, deficiência auditiva) com base nesse gene. Há uma seta da Genevariável de cada pessoa para a sua Traitvariável aleatória, codificando a ideia de que os genes de uma pessoa afetam a probabilidade de ela ter uma determinada característica. Enquanto isso, também há uma seta da Genevariável aleatória da mãe e do pai para a variável aleatória do filho Gene: os genes da criança dependem dos genes de seus pais.

Sua tarefa neste projeto é usar este modelo para fazer inferências sobre uma população. Dada a informação sobre as pessoas, quem são seus pais e se elas possuem uma característica observável específica (por exemplo, perda auditiva) causada por um determinado gene, sua IA inferirá a distribuição de probabilidade para os genes de cada pessoa, bem como a distribuição de probabilidade de qualquer pessoa manifestar a característica em questão.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/2/heredity.zip e descompacte-o.
Entendimento
Veja um dos conjuntos de dados de exemplo no datadiretório, abrindo-o data/family0.csv(você pode abri-lo em um editor de texto ou em um aplicativo de planilha como o Google Sheets, Excel ou Apple Numbers). Observe que a primeira linha define as colunas para este arquivo CSV: name, mother, father, e trait. A próxima linha indica que Harry tem Lily como mãe, James como pai e a célula vazia para traitsignifica que não sabemos se Harry possui a característica ou não. James, por sua vez, não tem pais listados no conjunto de dados (como indicado pelas células vazias para mothere father) e apresenta a característica (como indicado pelo 1na traitcélula). Lily, por outro lado, também não tem pais listados no conjunto de dados, mas não apresenta a característica (como indicado pelo 0na traitcélula).

Abra o arquivo heredity.pye observe primeiro a definição de `____` PROBS. PROBS`____` é um dicionário que contém uma série de constantes representando as probabilidades de vários eventos diferentes. Todos esses eventos estão relacionados à quantidade de cópias de um determinado gene que uma pessoa possui (doravante denominado simplesmente "o gene") e se essa pessoa apresenta uma determinada característica (doravante denominada "a característica") com base nesse gene. Os dados aqui apresentados são baseados, de forma geral, nas probabilidades da versão do gene GJB2 associada à deficiência auditiva e na característica de deficiência auditiva, mas, alterando esses valores, você poderia usar sua IA para inferir sobre outros genes e características também!

Primeiro, PROBS["gene"]representa a distribuição de probabilidade incondicional sobre o gene (ou seja, a probabilidade se não soubermos nada sobre os pais dessa pessoa). Com base nos dados do código de distribuição, parece que na população há 1% de chance de ter 2 cópias do gene, 3% de chance de ter 1 cópia do gene e 96% de chance de não ter nenhuma cópia do gene.

Em seguida, PROBS["trait"]representa a probabilidade condicional de uma pessoa apresentar uma característica (como deficiência auditiva). Isso, na verdade, são três distribuições de probabilidade diferentes: uma para cada valor possível de gene. Assim, PROBS["trait"][2]é a distribuição de probabilidade de uma pessoa ter a característica, dado que ela possui duas cópias do gene: neste caso, ela tem 65% de chance de apresentar a característica e 35% de chance de não apresentá-la. Enquanto isso, se uma pessoa não possui nenhuma cópia do gene, ela tem 1% de chance de apresentar a característica e 99% de chance de não apresentá-la.

Por fim, PROBS["mutation"]existe a probabilidade de um gene sofrer mutação, deixando de ser o gene em questão e passando a não ser mais esse gene, e vice-versa. Se uma mãe possui duas versões do gene, por exemplo, e transmite uma delas para o filho, há 1% de chance de que essa versão sofra mutação e deixe de ser o gene alvo. Por outro lado, se uma mãe não possui nenhuma versão do gene e, portanto, não o transmite para o filho, há 1% de chance de que essa versão sofra mutação e passe a ser o gene alvo. É possível, portanto, que mesmo que nenhum dos pais possua cópias do gene em questão, o filho possa ter uma ou até duas cópias do gene.

Em última análise, as probabilidades que você calcular serão baseadas nesses valores em PROBS.

Agora, observe a mainfunção. A função primeiro carrega dados de um arquivo para um dicionário people. peopleEm seguida, mapeia o nome de cada pessoa para outro dicionário contendo informações sobre ela: incluindo seu nome, sua mãe (se houver uma listada no conjunto de dados), seu pai (se houver um listado no conjunto de dados) e se ela apresenta a característica em questão ( Truese apresenta, Falsese não apresenta e Nonese não sabemos).

Em seguida, maindefine-se um dicionário de probabilidades probabilities, com todas as probabilidades inicialmente definidas como 0. É isso que seu projeto irá calcular: para cada pessoa, sua IA calculará a distribuição de probabilidade sobre quantas cópias do gene ela possui, bem como se ela apresenta ou não a característica. probabilities["Harry"]["gene"][1]Por exemplo, será a probabilidade de Harry ter 1 cópia do gene e probabilities["Lily"]["trait"][False]será a probabilidade de Lily não apresentar a característica.

Caso não esteja familiarizado, este probabilitiesdicionário é criado usando uma compreensão de dicionário em Python , que neste caso cria um par chave/valor para cada elemento personem nosso dicionário de elementos people.

Em última análise, buscamos calcular essas probabilidades com base em algumas evidências: dado que sabemos que certas pessoas exibem ou não a característica, gostaríamos de determinar essas probabilidades. Relembrando a aula, podemos calcular uma probabilidade condicional somando todas as probabilidades conjuntas que satisfazem a evidência e, em seguida, normalizando essas probabilidades para que a soma de cada uma seja igual a 1. Sua tarefa neste projeto é implementar três funções para fazer exatamente isso: joint_probabilitycalcular uma probabilidade conjunta, updateadicionar a probabilidade conjunta recém-calculada à distribuição de probabilidade existente e, por fim, normalizegarantir que a soma de todas as distribuições de probabilidade seja igual a 1.

Especificação
Conclua as implementações de joint_probability, update, e normalize.

A joint_probabilityfunção deve receber como entrada um dicionário de pessoas, juntamente com dados sobre quem possui quantas cópias de cada gene e quem manifesta a característica. A função deve retornar a probabilidade conjunta de todos esses eventos ocorrerem.

A função aceita quatro valores como entrada: people, one_gene, two_genes, e have_trait.
peopleé um dicionário de pessoas, conforme descrito na seção “Entendendo”. As chaves representam nomes e os valores são dicionários que contêm chaves mothere father. Você pode assumir que ou mothere fatherestão ambos em branco (sem informações parentais no conjunto de dados), ou motherque e fatherse referem a outras pessoas no peopledicionário.
one_geneé o conjunto de todas as pessoas para as quais queremos calcular a probabilidade de possuírem uma cópia do gene.
two_genesé o conjunto de todas as pessoas para as quais queremos calcular a probabilidade de possuírem duas cópias do gene.
have_traité um conjunto de todas as pessoas para as quais queremos calcular a probabilidade de possuírem a característica.
Para qualquer pessoa que não esteja em one_geneou two_genes, gostaríamos de calcular a probabilidade de que ela não possua nenhuma cópia do gene; e para qualquer pessoa que não esteja em have_trait, gostaríamos de calcular a probabilidade de que ela não possua a característica.
Por exemplo, se a família for composta por Harry, James e Lily, então, ao chamar esta função onde one_gene = {"Harry"}, two_genes = {"James"}, e , trait = {"Harry", "James"}deve-se calcular a probabilidade de Lily ter zero cópias do gene, Harry ter uma cópia do gene, James ter duas cópias do gene, Harry apresentar a característica, James apresentar a característica e Lily não apresentar a característica.
Para qualquer pessoa cujos pais não constem no conjunto de dados, utilize a distribuição de probabilidade PROBS["gene"]para determinar a probabilidade de ela possuir um número específico do gene.
Para qualquer pessoa com pais no conjunto de dados, cada pai transmitirá um de seus dois genes para seu filho aleatoriamente, e existe a PROBS["mutation"]possibilidade de que esse gene sofra mutação (deixe de ser o gene e passe a não ser mais, ou vice-versa).
Utilize a distribuição de probabilidade PROBS["trait"]para calcular a probabilidade de uma pessoa possuir ou não uma determinada característica.
A updatefunção adiciona uma nova probabilidade de distribuição conjunta às distribuições de probabilidade existentes em probabilities.

A função aceita cinco valores como entrada: probabilities, one_gene, two_genes, have_trait, e p.
probabilitiesÉ um dicionário de pessoas conforme descrito na seção “Entendendo”. Cada pessoa é associada a uma "gene"distribuição e a uma "trait"distribuição.
one_geneé um conjunto de pessoas com uma cópia do gene na distribuição conjunta atual.
two_genesé um conjunto de pessoas com duas cópias do gene na distribuição conjunta atual.
have_traité um conjunto de pessoas com a característica na distribuição conjunta atual.
pé a probabilidade da distribuição conjunta.
Para cada pessoa personem probabilities, a função deve atualizar a probabilities[person]["gene"]distribuição e probabilities[person]["trait"]a distribuição adicionando pao valor apropriado em cada distribuição. Todos os outros valores devem permanecer inalterados.
Por exemplo, se "Harry"estivesse em ambos two_genese em have_trait, então pseria adicionado a probabilities["Harry"]["gene"][2]e a probabilities["Harry"]["trait"][True].
A função não deve retornar nenhum valor: ela apenas precisa atualizar o probabilitiesdicionário.
A normalizefunção atualiza um dicionário de probabilidades de forma que cada distribuição de probabilidade seja normalizada (ou seja, a soma seja igual a 1, com as proporções relativas iguais).

A função aceita um único valor: probabilities.
probabilitiesÉ um dicionário de pessoas conforme descrito na seção “Entendendo”. Cada pessoa é associada a uma "gene"distribuição e a uma "trait"distribuição.
Para ambas as distribuições de cada pessoa em probabilities, esta função deve normalizar essa distribuição de forma que os valores na distribuição somem 1 e os valores relativos na distribuição sejam os mesmos.
Por exemplo, se ` probabilities["Harry"]["trait"][True]a` fosse igual a `b` 0.1e ` probabilities["Harry"]["trait"][False]c` fosse igual a `c` 0.3, então sua função deveria atualizar o primeiro valor para `a` 0.25e o segundo valor para `c` 0.75: os números agora somam 1, e o segundo valor ainda é três vezes maior que o primeiro.
A função não deve retornar nenhum valor: ela apenas precisa atualizar o probabilitiesdicionário.
Você não deve modificar nada heredity.pyalém das três funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar `python3` numpyou `python4` pandas, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros.

Exemplo de probabilidade conjunta
Para ajudar você a pensar em como calcular probabilidades conjuntas, incluímos um exemplo abaixo.

Considere o seguinte valor para people:

{
  'Harry': {'name': 'Harry', 'mother': 'Lily', 'father': 'James', 'trait': None},
  'James': {'name': 'James', 'mother': None, 'father': None, 'trait': True},
  'Lily': {'name': 'Lily', 'mother': None, 'father': None, 'trait': False}
}
Mostraremos aqui o cálculo de joint_probability(people, {"Harry"}, {"James"}, {"James"}). Com base nos argumentos, one_geneé {"Harry"}, two_genesé {"James"}e have_traité {"James"}. Isso representa, portanto, a probabilidade de que: Lily tenha 0 cópias do gene e não apresente a característica, Harry tenha 1 cópia do gene e não apresente a característica, e James tenha 2 cópias do gene e apresente a característica.

Começamos com Lily (a ordem em que consideramos as pessoas não importa, desde que multipliquemos os valores corretos, já que a multiplicação é comutativa). Lily tem 0 cópias do gene com probabilidade 0.96(isto é PROBS["gene"][0]). Dado que ela tem 0 cópias do gene, ela não possui a característica com probabilidade 0.99(isto é PROBS["trait"][0][False]). Assim, a probabilidade de ela ter 0 cópias do gene e não possuir a característica é 0.96 * 0.99 = 0.9504.

Em seguida, consideremos James. James tem 2 cópias do gene com probabilidade 0.01(isto é, PROBS["gene"][2]). Dado que ele tem 2 cópias do gene, a probabilidade de ele ter a característica é 0.65. Assim, a probabilidade de ele ter 2 cópias do gene e ter a característica é 0.01 * 0.65 = 0.0065.

Finalmente, vamos considerar Harry. Qual é a probabilidade de Harry ter 1 cópia do gene? Há duas maneiras de isso acontecer. Ou ele herda o gene da mãe e não do pai, ou ele herda o gene do pai e não da mãe. Sua mãe, Lily, tem 0 cópias do gene, então Harry herdará o gene da mãe com probabilidade 0.01(isso é PROBS["mutation"]), já que a única maneira de herdar o gene da mãe seria se ela sofresse uma mutação; inversamente, Harry não herdará o gene da mãe com probabilidade 0.99. Seu pai, James, tem 2 cópias do gene, então Harry herdará o gene do pai com probabilidade 0.99(isso é 1 - PROBS["mutation"]), mas herdará o gene da mãe com probabilidade 0.01(a chance de uma mutação). A soma desses dois casos resulta em 0.99 * 0.99 + 0.01 * 0.01 = 0.9802, a probabilidade de Harry ter 1 cópia do gene.

Dado que Harry tem 1 cópia do gene, a probabilidade de ele não ter a característica é 0.44(isto é PROBS["trait"][1][False]). Portanto, a probabilidade de Harry ter 1 cópia do gene e não ter a característica é 0.9802 * 0.44 = 0.431288.

Portanto, a probabilidade conjunta total é simplesmente o resultado da multiplicação de todos esses valores para cada uma das três pessoas: 0.9504 * 0.0065 * 0.431288 = 0.0026643247488.

Dicas
Lembre-se de que, para calcular a probabilidade conjunta de múltiplos eventos, basta multiplicar essas probabilidades. Mas lembre-se também de que, para qualquer criança, a probabilidade de ela ter um determinado número de genes depende dos genes que seus pais possuem.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/heredity
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 heredity.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/heredity
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/heredity.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)