projeto1 = Analisador sintático

A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para analisar frases e extrair sintagmas nominais.

$ python parser.py
Sentence: Holmes sat.
        S
   _____|___
  NP        VP
  |         |
  N         V
  |         |
holmes     sat

Noun Phrase Chunks
holmes
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Uma tarefa comum no processamento de linguagem natural é a análise sintática, o processo de determinar a estrutura de uma frase. Isso é útil por vários motivos: conhecer a estrutura de uma frase pode ajudar o computador a entender melhor o seu significado e também a extrair informações dela. Em particular, costuma ser útil extrair sintagmas nominais de uma frase para compreender sobre o que ela trata.

Neste problema, usaremos o formalismo da gramática livre de contexto para analisar frases em inglês e determinar sua estrutura. Lembre-se de que, em uma gramática livre de contexto, aplicamos repetidamente regras de reescrita para transformar símbolos em outros símbolos. O objetivo é começar com um símbolo não terminal S(representando uma frase) e aplicar repetidamente regras da gramática livre de contexto até gerar uma frase completa de símbolos terminais (ou seja, palavras). A regra S -> N V, por exemplo, significa que o Ssímbolo pode ser reescrito como N V(um substantivo seguido de um verbo). Se também tivermos as regras N -> "Holmes"e V -> "sat", podemos gerar a frase completa "Holmes sat.".

É claro que sintagmas nominais nem sempre são tão simples quanto uma única palavra como "a" "Holmes". Podemos ter sintagmas nominais como " "my companion"a" ou "a country walk""b" "the day before Thursday", que exigem regras mais complexas para serem explicados. Para explicar o sintagma "a" "my companion", por exemplo, podemos imaginar uma regra como:

NP -> N | Det N
Nesta regra, dizemos que um NP(um “sintagma nominal”) pode ser apenas um substantivo ( N) ou um determinante ( Det) seguido de um substantivo, onde determinantes incluem palavras como "a", "the", e "my". A barra vertical ( |) indica que existem várias maneiras possíveis de reescrever um NP, com cada reescrita possível separada por uma barra.

Para incorporar essa regra em nossa análise sintática ( S), também precisaremos modificar nossa S -> N Vregra para permitir sintagmas nominais ( NP) como sujeito da frase. Entende como? E para lidar com tipos mais complexos de sintagmas nominais, talvez precisemos modificar ainda mais nossa gramática.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/6/parser.zip e descompacte-o.
Dentro do parserdiretório, execute o comando pip3 install -r requirements.txtpara instalar a dependência deste projeto: nltkpara processamento de linguagem natural.
Entendimento
Primeiro, examine os arquivos de texto no sentencesdiretório. Cada arquivo contém uma frase em inglês. Seu objetivo neste problema é escrever um analisador sintático capaz de interpretar todas essas frases.

Observe agora o arquivo `__init__` parser.pye note as regras de gramática livre de contexto definidas no início do arquivo. Já definimos para você um conjunto de regras para gerar símbolos terminais (na variável global `__init__` TERMINALS). Observe que ` Adj__init__` é um símbolo não terminal que gera adjetivos, Advadvérbios, Conjconjunções, Detdeterminantes, Nsubstantivos (distribuídos em várias linhas para facilitar a leitura), Ppreposições e Vverbos.

A seguir, temos a definição de NONTERMINALS, que conterá todas as regras de gramática livre de contexto para gerar símbolos não terminais. No momento, existe apenas uma regra: S -> N V. Com apenas essa regra, podemos gerar frases como "Holmes arrived."ou "He chuckled.", mas não frases mais complexas do que isso. Editar as NONTERMINALSregras para que todas as frases possam ser analisadas ficará a seu critério!

Em seguida, observe a mainfunção. Ela primeiro aceita uma frase como entrada, seja de um arquivo ou inserida pelo usuário. A frase é pré-processada (pela preprocessfunção) e então analisada de acordo com a gramática livre de contexto definida pelo arquivo. As árvores resultantes são impressas, e todos os "pedaços de sintagma nominal" (definidos na Especificação) também são impressos (pela np_chunkfunção).

Além de escrever regras gramaticais independentes de contexto para analisar essas frases, as funções ` preprocessand` np_chunkficam a seu critério!

Especificação
Complete a implementação de preprocesse np_chunk, e complete as regras de gramática livre de contexto definidas em NONTERMINALS.

A preprocessfunção deve aceitar um sentencevalor como entrada e retornar uma lista com as palavras em minúsculas.
Você pode assumir que sentenceserá uma string.
Você deve usar a função nltk's word_tokenizepara realizar a tokenização.
Sua função deve retornar uma lista de palavras, onde cada palavra é uma string em minúsculas.
Qualquer palavra que não contenha pelo menos um caractere alfabético (por exemplo, " .ou 28") deve ser excluída da lista retornada.
A NONTERMINALSvariável global deve ser substituída por um conjunto de regras gramaticais livres de contexto que, quando combinadas com as regras em TERMINALS, permitam a análise de todas as frases no sentences/diretório.
Cada regra deve estar em sua própria linha. Cada regra deve incluir os ->caracteres que indicam qual símbolo está sendo substituído e, opcionalmente, pode incluir |símbolos se houver várias maneiras de reescrever um símbolo.
Você não precisa manter a regra existente S -> N Vem sua solução, mas sua primeira regra deve começar com " S ->já que S(representando uma frase) é o símbolo inicial".
Você pode adicionar quantos símbolos não terminais desejar.
Use o símbolo não terminal NPpara representar um "sintagma nominal", como o sujeito de uma frase.
A np_chunkfunção deve aceitar um argumento treerepresentando a sintaxe de uma frase e retornar uma lista de todos os sintagmas nominais presentes nessa frase.
Para este problema, um "pedaço de sintagma nominal" é definido como um sintagma nominal que não contém outros sintagmas nominais em seu interior. Em termos mais formais, um pedaço de sintagma nominal é uma subárvore da árvore original cujo rótulo é NPe que, por sua vez, não contém outros sintagmas nominais como subárvores.
Por exemplo, se `a` "the home"é um bloco de sintagma nominal, então `b` "the armchair in the home"não é um bloco de sintagma nominal, porque este último contém o primeiro como uma subárvore.
Você pode assumir que a entrada será um nltk.treeobjeto cujo rótulo é S(isto é, a entrada será uma árvore representando uma frase).
Sua função deve retornar uma lista de nltk.treeobjetos, onde cada elemento tem o rótulo NP.
Você provavelmente achará a documentação nltk.treeútil para identificar como manipular um nltk.treeobjeto.
Você não deve modificar nada além parser.pydas funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você precisará modificar a definição de NONTERMINALS, mas não deve modificar a definição de TERMINALS.

Dicas
É de se esperar que seu analisador sintático gere algumas frases que você considere sintática ou semanticamente incorretas. Portanto, não precisa se preocupar se o seu analisador sintático permitir a análise de frases sem sentido como essa."His Thursday chuckled in a paint."
Dito isso, você deve evitar a geração excessiva de frases sempre que possível. Por exemplo, seu analisador sintático definitivamente não deve aceitar frases como"Armchair on the sat Holmes."
Você também deve evitar a geração insuficiente de frases. Uma regra como essa S -> N V Det Adj Adj Adj N P Det N P Det Ntecnicamente geraria a frase 10 com sucesso, mas não de uma forma particularmente útil ou generalizável.
As regras no código-fonte da aula são (intencionalmente) um conjunto de regras muito simplificado e, como resultado, podem sofrer de geração excessiva. Você pode (e deve) fazer modificações nessas regras para tentar torná-las o mais gerais possível sem gerar geração excessiva. Em particular, considere como você poderia fazer com que seu analisador sintático aceitasse a frase "Holmes sentou-se na poltrona." (e "Holmes sentou-se na poltrona vermelha." e "Holmes sentou-se na pequena poltrona vermelha."), mas que não aceitasse a frase "Holmes sentou-se na a poltrona."
É de se esperar que seu analisador sintático gere múltiplas maneiras de interpretar uma frase. A gramática inglesa é inerentemente ambígua!
Na nltk.treedocumentação, você poderá achar as funções label`and` subtreesparticularmente úteis.
Para se concentrar em testar seu analisador sintático antes de trabalhar na segmentação de sintagmas nominais, pode ser útil fazer com que ele np_chunkretorne temporariamente uma lista vazia [], para que seu programa possa operar sem a segmentação de sintagmas nominais enquanto você testa as outras partes do programa.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/parser
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 parser.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/parser
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/parser.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)

projeto = Atenção

A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para prever uma palavra oculta em uma sequência de texto.

$ python mask.py
Text: We turned down a narrow lane and passed through a small [MASK].
We turned down a narrow lane and passed through a small field.
We turned down a narrow lane and passed through a small clearing.
We turned down a narrow lane and passed through a small park.

$ python mask.py
Text: Then I picked up a [MASK] from the table.
Then I picked up a book from the table.
Then I picked up a bottle from the table.
Then I picked up a plate from the table.
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Uma maneira de criar modelos de linguagem é construir um Modelo de Linguagem Mascarado, onde um modelo de linguagem é treinado para prever uma palavra "mascarada" que está ausente em uma sequência de texto. O BERT é um modelo de linguagem baseado em Transformers desenvolvido pelo Google, e foi treinado com essa abordagem: o modelo de linguagem foi treinado para prever uma palavra mascarada com base nas palavras contextuais ao redor.

O BERT utiliza uma arquitetura Transformer e, portanto, emprega um mecanismo de atenção para compreender a linguagem. No modelo base do BERT, o Transformer utiliza 12 camadas, onde cada camada possui 12 cabeças de autoatenção, totalizando 144 cabeças de autoatenção.

Este projeto será composto por duas partes:

Primeiro, usaremos a transformersbiblioteca Python , desenvolvida pela empresa de software de IA Hugging Face, para escrever um programa que utiliza o BERT para prever palavras mascaradas. O programa também gerará diagramas que visualizam as pontuações de atenção, com um diagrama gerado para cada uma das 144 cabeças de atenção.

Em segundo lugar, analisaremos os diagramas gerados pelo nosso programa para tentar entender a que os núcleos de atenção do BERT podem estar prestando atenção enquanto ele tenta compreender nossa linguagem natural.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/6/attention.zip e descompacte-o.
Dentro do attentiondiretório, execute o comando pip3 install -r requirements.txtpara instalar as dependências deste projeto.
Entendimento
Primeiro, observe o mask.pyprograma. Na mainfunção, o usuário é inicialmente solicitado a inserir um texto. O texto inserido deve conter um token de máscara [MASK]representando a palavra que nosso modelo de linguagem deve tentar prever. A função então utiliza um analisador lógico AutoTokenizerpara receber a entrada e dividi-la em tokens.

No modelo BERT, cada token distinto possui seu próprio número de identificação. Um ID, dado por `__id` tokenizer.mask_token_id, corresponde ao [MASK]token `__id`. A maioria dos outros tokens representa palavras, com algumas exceções. O [CLS]token `__id` sempre aparece no início de uma sequência de texto. O [SEP]token `__id` aparece no final de uma sequência de texto e é usado para separar sequências umas das outras. Às vezes, uma única palavra é dividida em vários tokens: por exemplo, o BERT trata a palavra "intelligently" como dois tokens: `__id` intelligente `__id` ##ly.

Em seguida, usamos uma instância de TFBertForMaskedLMpara prever um token mascarado usando o modelo de linguagem BERT. Os tokens de entrada ( inputs) são passados ​​para o modelo e, em seguida, procuramos os Ktokens de saída mais frequentes. A sequência original é impressa com o token mascarado substituído por cada um dos tokens de saída previstos.

Finalmente, o programa chama a visualize_attentionsfunção, que deve gerar diagramas dos valores de atenção para a sequência de entrada para cada uma das cabeças de atenção do BERT.

A maior parte do código já foi escrita para você, mas as implementações de get_mask_token_index, get_color_for_attention_score, e visualize_attentionsficam a seu critério!

Após concluir essas três funções, o mask.pyprograma irá gerar diagramas de atenção. Esses diagramas podem nos dar algumas informações sobre o que o BERT aprendeu a priorizar ao tentar interpretar a linguagem. Por exemplo, abaixo está o diagrama de atenção para a Camada 3, Cabeçalho 10, ao processar a frase “Então eu peguei uma [MÁSCARA] da mesa”.

Camada de atenção 3, Cabeça 10

Lembre-se de que cores mais claras representam maior peso de atenção e cores mais escuras representam menor peso de atenção. Neste caso, este núcleo de atenção parece ter aprendido um padrão muito claro: cada palavra está prestando atenção à palavra que a segue imediatamente. A palavra "então", por exemplo, é representada pela segunda linha do diagrama, e nessa linha a célula mais brilhante é a célula correspondente à coluna "i", sugerindo que a palavra "então" está prestando muita atenção à palavra "i". O mesmo vale para os outros elementos da frase.

Você pode tentar executar o processamento mask.pyem outras frases para verificar se a Camada 3, Cabeçalho 10, continua seguindo esse padrão. E intuitivamente, faz sentido que o BERT aprenda a identificar esse padrão: entender uma palavra em uma sequência de texto muitas vezes depende de saber qual palavra vem a seguir, então ter um cabeçalho de atenção (ou vários) dedicado a prestar atenção à próxima palavra pode ser útil.

Este cabeçalho de atenção é particularmente claro, mas, frequentemente, os cabeçalhos de atenção são mais ruidosos e podem exigir uma interpretação mais aprofundada para deduzir a que o BERT está prestando atenção.

Digamos, por exemplo, que estejamos curiosos para saber se o BERT leva em consideração o papel dos advérbios. Podemos fornecer ao modelo uma frase como "A tartaruga se moveu lentamente pela [MASK]" e, em seguida, observar os diagramas de atenção resultantes para verificar se o modelo de linguagem parece perceber que "lentamente" é um advérbio que modifica a palavra "moveu". Observando os diagramas de atenção resultantes, um que pode chamar sua atenção é a Camada 4, Cabeçalho 11.

Camada de atenção 4, Cabeça 11

Essa cabeça de atenção é definitivamente mais ruidosa: não é imediatamente óbvio o que ela está fazendo exatamente. Mas observe que, para o advérbio "lentamente", ela presta mais atenção ao verbo que modifica: "moveu-se". O mesmo acontece se invertermos a ordem do verbo e do advérbio.

Camada de atenção 4, Cabeça 11

E parece ser verdade até mesmo para uma frase em que o advérbio e o verbo que ele modifica não estão diretamente lado a lado.

Camada de atenção 4, Cabeça 11

Portanto, podemos supor razoavelmente que essa cabeça de atenção aprendeu a prestar atenção à relação entre advérbios e as palavras que eles modificam. As camadas de atenção nem sempre se alinham consistentemente com nossas expectativas para uma relação específica entre palavras, e nem sempre correspondem a uma relação interpretável por humanos, mas podemos fazer suposições com base no que elas parecem representar — e você fará exatamente isso neste projeto!

Especificação
Primeiro, conclua a implementação de get_mask_token_index, get_color_for_attention_score, e visualize_attentions.

A get_mask_token_indexfunção aceita o ID do token de máscara (representado como um `<nome_do_token> int`) e o `<nome_do_token>` gerado pelo tokenizador inputs, que será do tipo `<nome_do_token>` transformers.BatchEncoding. Ela deve retornar o índice do token de máscara na sequência de tokens de entrada.
O índice deve ser indexado a partir de 0. Por exemplo, se o terceiro ID de entrada for o ID do token de máscara, sua função deverá retornar 2.
Se o token de máscara não estiver presente na sequência de entrada, sua função deverá retornar None.
Você pode assumir que não haverá mais de um token de máscara na sequência de entrada.
Pode ser útil consultar a transformersdocumentação, em particular o valor de retorno da chamada de um tokenizador , para ver quais campos ele BatchEncodingterá e que você poderá querer acessar.
A get_color_for_attention_scorefunção deve aceitar uma pontuação de atenção (um valor entre 0 0e 1 1, inclusive) e retornar uma tupla de três inteiros representando uma tripla RGB (um valor vermelho, um valor verde e um valor azul) para a cor a ser usada naquela célula de atenção no diagrama de atenção.
Se a pontuação de atenção for 0 0, a cor deve ser totalmente preta (valor 0 (0, 0, 0)). Se a pontuação de atenção for 1 1, a cor deve ser totalmente branca (valor 0 (255, 255, 255)). Para pontuações de atenção intermediárias, a cor deve ser um tom de cinza que varia linearmente com a pontuação de atenção.
Para que uma cor seja um tom de cinza, os valores de vermelho, azul e verde devem ser iguais.
Os valores vermelho, verde e azul devem ser todos inteiros, mas você pode escolher se deseja truncar ou arredondar os valores. Por exemplo, para a pontuação de atenção 0.25, sua função pode retornar 0 (63, 63, 63)ou 1 (64, 64, 64), já que 25% de 255 é 63,75.
A visualize_attentionsfunção aceita uma sequência de tokens(uma lista de strings), bem como attentions, que contém todas as pontuações de atenção geradas pelo modelo. Para cada cabeça de atenção, a função deve gerar um diagrama de visualização de atenção, como ao chamar generate_diagram.
O valor attentionsé uma tupla de tensores (um "tensor" pode ser entendido como uma matriz multidimensional neste contexto).
Para acessar o attentionsvalor e obter os valores de um cabeçalho de atenção específico, você pode fazer isso como attentions[i][j][k], onde ié o índice da camada de atenção, jé o índice do número do feixe (sempre 0em nosso caso) e ké o índice do cabeçalho de atenção na camada.
Esta função contém uma implementação existente que gera apenas um único diagrama de atenção, para o primeiro nó de atenção na primeira camada de atenção. Sua tarefa é estender essa implementação para gerar diagramas para todos os nós de atenção e camadas.
A generate_diagramfunção espera que as duas primeiras entradas sejam o número da camada e o número do cabeçalho. Esses números devem ser indexados a partir de 1. Em outras palavras, para o primeiro cabeçalho de atenção e camada de atenção (cada um com índice 0), layer_numberdevem ser 1e também head_numberdevem ser .1
Após implementar as três funções acima, você poderá executar o programa mask.pypara prever palavras mascaradas e gerar diagramas de atenção. A segunda parte deste projeto consiste em analisar esses diagramas de atenção para frases de sua escolha, a fim de inferir o papel que os núcleos de atenção específicos desempenham no processo de compreensão da linguagem. Você deverá preencher sua análise em [inserir URL aqui] analysis.md.

Complete o TODOsformulário no analysis.md.
Você deve descrever pelo menos dois núcleos de atenção para os quais identificou alguma relação entre as palavras que o núcleo parece ter aprendido. Em cada caso, escreva uma ou duas frases descrevendo a que o núcleo parece estar prestando atenção e forneça pelo menos duas frases de exemplo que você inseriu no modelo para chegar à sua conclusão.
A seção “Compreensão” desta especificação do projeto inclui dois exemplos para você: Camada 3, Cabeçalho 10, onde os tokens parecem levar em consideração os tokens que os seguem; e Camada 4, Cabeçalho 11, onde os advérbios parecem levar em consideração os verbos que modificam. Os aspectos da linguagem que você identificar devem ser diferentes desses dois exemplos.
Os núcleos de atenção podem ser ruidosos, então nem sempre terão interpretações humanas claras. Às vezes, podem prestar atenção a mais do que apenas a relação que você descreve, e às vezes não identificarão a relação que você descreve em todas as frases. Tudo bem! O objetivo aqui é fazer inferências sobre a atenção com base em nossa intuição humana para a linguagem, não necessariamente identificar exatamente qual é o papel de cada núcleo de atenção.
Você pode procurar qualquer relação entre palavras que lhe interesse. Se estiver buscando ideias, você pode considerar qualquer uma das seguintes: a relação entre verbos e seus objetos diretos , preposições , pronomes , adjetivos , determinantes ou ocorrências de palavras, prestando atenção às ocorrências que os precedem.
Dicas
Ao analisar diagramas de atenção, você frequentemente encontrará muitos tokens em muitos núcleos de atenção que direcionam fortemente a atenção para os tokens [SEP]"ou" [CLS]. Isso pode ocorrer quando não há uma palavra relevante para se concentrar em um determinado núcleo de atenção.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/attention
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 mask.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/attention
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/attention.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)