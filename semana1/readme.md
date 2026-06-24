projeto1 = Cavaleiros
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Escreva um programa para resolver quebra-cabeças lógicos.

Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Em 1978, o lógico Raymond Smullyan publicou "Qual é o nome deste livro?", um livro de quebra-cabeças lógicos. Entre os quebra-cabeças do livro, havia uma classe que Smullyan chamou de quebra-cabeças de "Cavaleiros e Patifes".

Em um enigma de Cavaleiros e Patifes, as seguintes informações são fornecidas: Cada personagem é um cavaleiro ou um patife. Um cavaleiro sempre dirá a verdade: se um cavaleiro disser uma frase, essa frase será verdadeira. Por outro lado, um patife sempre mentirá: se um patife disser uma frase, essa frase será falsa.

O objetivo do enigma é, dado um conjunto de frases ditas por cada um dos personagens, determinar, para cada personagem, se ele é um cavaleiro ou um patife.

Por exemplo, considere um quebra-cabeça simples com apenas um personagem chamado A. A diz: "Eu sou ao mesmo tempo um cavaleiro e um patife."

Logicamente, poderíamos raciocinar que, se A fosse um cavaleiro, então essa frase teria que ser verdadeira. Mas sabemos que a frase não pode ser verdadeira, porque A não pode ser ao mesmo tempo um cavaleiro e um patife – sabemos que cada personagem é ou um cavaleiro ou um patife, mas não ambos. Portanto, poderíamos concluir que A deve ser um patife.

Esse quebra-cabeça era relativamente simples. Com mais caracteres e mais frases, os quebra-cabeças podem ficar mais complexos! Sua tarefa neste problema é determinar como representar esses quebra-cabeças usando lógica proposicional, de forma que uma IA executando um algoritmo de verificação de modelos possa resolvê-los para nós.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/1/knights.zip e descompacte-o.
Entendimento
Observe o logic.pyarquivo , que você talvez se lembre da Aula 1. Não é necessário entender tudo nele, mas note que ele define diversas classes para diferentes tipos de conectivos lógicos. Essas classes podem ser compostas umas dentro das outras, de modo que uma expressão como And(Not(A), Or(B, C))representa a sentença lógica que afirma que o símbolo Anão é verdadeiro e que o símbolo Bou o símbolo Cé verdadeiro (onde “ou” aqui se refere ao “ou” inclusivo, não exclusivo).

Lembre-se que logic.pytambém contém uma função model_check. model_checkEla recebe uma base de conhecimento e uma consulta. A base de conhecimento é uma única sentença lógica: se várias sentenças lógicas forem conhecidas, elas podem ser unidas em uma Andexpressão. model_checkA função considera recursivamente todos os modelos possíveis e retorna verdadeiro Truese a base de conhecimento implica a consulta, e retorna falso Falsecaso contrário.

Agora, observe a figura puzzle.py. No topo, definimos seis símbolos proposicionais. AKnight, por exemplo, representa a frase "A é um cavaleiro", enquanto AKnaverepresenta a frase "A é um patife". Definimos símbolos proposicionais semelhantes para os personagens B e C também.

A seguir, apresentamos quatro bases de conhecimento diferentes: knowledge0, knowledge1, knowledge2, e knowledge3, que conterão o conhecimento necessário para deduzir as soluções dos próximos Enigmas 0, 1, 2 e 3, respectivamente. Observe que, por enquanto, cada uma dessas bases de conhecimento está vazia. É aí que você entra!

A mainfunção puzzle.pypercorre todos os quebra-cabeças e usa verificação de modelo para calcular, com base no conhecimento sobre aquele quebra-cabeça, se cada personagem é um cavaleiro ou um patife, imprimindo quaisquer conclusões que o algoritmo de verificação de modelo seja capaz de tirar.

Especificação
Adicione conhecimento às bases de conhecimento knowledge0, knowledge1, knowledge2, e knowledge3para resolver os seguintes quebra-cabeças.

O quebra-cabeça 0 é o quebra-cabeça do plano de fundo. Ele contém um único caractere, A.
A diz: "Sou ao mesmo tempo cavaleiro e patife."
O quebra-cabeça 1 tem dois personagens: A e B.
A diz: "Nós dois somos patifes."
B não diz nada.
O quebra-cabeça 2 tem dois personagens: A e B.
A diz: "Somos do mesmo tipo."
B diz: "Somos de tipos diferentes."
O quebra-cabeça 3 tem três personagens: A, B e C.
A diz "Eu sou um cavaleiro" ou "Eu sou um patife", mas você não sabe qual das duas opções.
B diz: "A disse: 'Eu sou um patife.'"
Então B diz: "C é um patife."
C diz: "A é um cavaleiro."
Em cada um dos enigmas acima, cada personagem é um cavaleiro ou um patife. Toda frase dita por um cavaleiro é verdadeira, e toda frase dita por um patife é falsa.

Após concluir a pesquisa na base de conhecimento sobre um problema, você poderá executar o comando python puzzle.pypara visualizar a solução do enigma.

Dicas
Para cada base de conhecimento, você provavelmente desejará codificar dois tipos diferentes de informações: (1) informações sobre a estrutura do próprio problema (ou seja, informações fornecidas na definição de um quebra-cabeça de Cavaleiro e Valete) e (2) informações sobre o que os personagens realmente disseram.
Considere o que significa quando uma frase é dita por um personagem. Em que condições essa frase é verdadeira? Em que condições essa frase é falsa? Como você pode expressar isso como uma frase lógica?
Existem várias bases de conhecimento possíveis para cada enigma que calcularão o resultado correto. Você deve tentar escolher uma base de conhecimento que ofereça a tradução mais direta das informações do enigma, em vez de realizar raciocínio lógico por conta própria. Você também deve considerar qual seria a representação mais concisa das informações do enigma.
Por exemplo, para o Enigma 0, definir knowledge0 = AKnaveresultaria na saída correta, já que, por meio do nosso próprio raciocínio, sabemos que A deve ser um patife. Mas fazer isso seria contrário ao espírito deste problema: o objetivo é que sua IA faça o raciocínio por você.
Você não deve precisar (nem deve) modificar logic.pynada para resolver este problema.
Testando
Diferentemente da maioria dos outros problemas do curso, você precisa acertar 100% dos exercícios do Cavaleiro para ser aprovado. Isso é uma exceção à regra geral do curso, que considera uma nota de aprovação de 70%. Fique atento!

Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/knights
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 puzzle.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/knights
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/knights.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)

Projeto 2 = Campo minado
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para jogar Campo Minado.

Jogo Campo Minado

Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Campo minado
Campo Minado é um jogo de quebra-cabeça que consiste em uma grade de células, onde algumas delas contêm "minas" escondidas. Clicar em uma célula que contém uma mina a detona, fazendo com que o jogador perca o jogo. Clicar em uma célula "segura" (ou seja, uma célula que não contém uma mina) revela um número que indica quantas células vizinhas — onde uma vizinha é uma célula que está a um quadrado à esquerda, à direita, acima, abaixo ou na diagonal da célula em questão — contêm uma mina.

Neste jogo Campo Minado 3x3, por exemplo, os 1valores três indicam que cada uma dessas células tem uma célula vizinha que é uma mina. Os 0valores quatro indicam que cada uma dessas células não tem nenhuma mina vizinha.

Exemplos de números de células seguras

Com base nessas informações, um jogador lógico poderia concluir que deve haver uma mina na célula inferior direita e que não há mina na célula superior esquerda, pois somente nesse caso os rótulos numéricos em cada uma das outras células seriam precisos.

O objetivo do jogo é sinalizar (ou seja, identificar) cada uma das minas. Em muitas implementações do jogo, incluindo a deste projeto, o jogador pode sinalizar uma mina clicando com o botão direito do mouse em uma célula (ou clicando com dois dedos, dependendo do computador).

Lógica Proposicional
Seu objetivo neste projeto será construir uma IA capaz de jogar Campo Minado. Lembre-se de que agentes baseados em conhecimento tomam decisões considerando sua base de conhecimento e fazendo inferências com base nesse conhecimento.

Uma forma de representar o conhecimento de uma IA sobre um jogo de Campo Minado seria tornar cada célula uma variável proposicional que é verdadeira se a célula contém uma mina e falsa caso contrário.

A que informações a IA tem acesso? Bem, a IA saberia sempre que uma célula segura fosse clicada e teria acesso ao número correspondente a essa célula. Considere o seguinte tabuleiro de Campo Minado, onde a célula do meio foi revelada e as demais células foram identificadas com uma letra para fins de discussão.

Célula do meio com vizinhos identificados

Que informações temos agora? Parece que agora sabemos que uma das oito células vizinhas é uma mina. Portanto, poderíamos escrever uma expressão lógica como a abaixo para indicar que uma das células vizinhas é uma mina.

Or(A, B, C, D, E, F, G, H)
Mas, na verdade, sabemos mais do que essa expressão indica. A sentença lógica acima expressa a ideia de que pelo menos uma dessas oito variáveis ​​é verdadeira. Mas podemos fazer uma afirmação mais forte: sabemos que exatamente uma das oito variáveis ​​é verdadeira. Isso nos dá uma sentença de lógica proposicional como a seguinte.

Or(
    And(A, Not(B), Not(C), Not(D), Not(E), Not(F), Not(G), Not(H)),
    And(Not(A), B, Not(C), Not(D), Not(E), Not(F), Not(G), Not(H)),
    And(Not(A), Not(B), C, Not(D), Not(E), Not(F), Not(G), Not(H)),
    And(Not(A), Not(B), Not(C), D, Not(E), Not(F), Not(G), Not(H)),
    And(Not(A), Not(B), Not(C), Not(D), E, Not(F), Not(G), Not(H)),
    And(Not(A), Not(B), Not(C), Not(D), Not(E), F, Not(G), Not(H)),
    And(Not(A), Not(B), Not(C), Not(D), Not(E), Not(F), G, Not(H)),
    And(Not(A), Not(B), Not(C), Not(D), Not(E), Not(F), Not(G), H)
)
Essa é uma expressão bem complexa! E isso é só para expressar o que significa uma célula ter um valor " 1a". Se uma célula tiver um valor "b" 2ou 3"c" ou algum outro valor, a expressão poderia ser ainda mais longa.

Tentar realizar a verificação de modelos nesse tipo de problema também se tornaria rapidamente inviável: em uma grade 8x8, o tamanho usado pela Microsoft para o nível Iniciante, teríamos 64 variáveis ​​e, portanto, 2^64 modelos possíveis para verificar — um número muito grande para um computador computar em um tempo razoável. Precisamos de uma representação melhor do conhecimento para esse problema.

Representação do conhecimento
Em vez disso, representaremos cada frase do conhecimento da nossa IA da seguinte forma:

{A, B, C, D, E, F, G, H} = 1
Toda sentença lógica nesta representação tem duas partes: um conjunto de células cellsno tabuleiro que estão envolvidas na sentença e um número count, representando a quantidade de células que contêm minas. A sentença lógica acima afirma que, dentre as células A, B, C, D, E, F, G e H, exatamente uma delas é uma mina.

Por que essa representação é útil? Em parte, ela se presta bem a certos tipos de inferência. Considere o jogo abaixo.

Jogo Campo Minado onde as células podem ser consideradas seguras.

Usando o conhecimento do número no canto inferior esquerdo, podemos construir a frase {D, E, G} = 0de forma a significar que, das células D, E e G, exatamente 0 delas são minas. Intuitivamente, podemos inferir dessa frase que todas as células devem ser seguras. Por extensão, sempre que tivermos uma frase cujo valor countseja 0, sabemos que todos os valores dessa frase cellsdevem ser seguros.

Da mesma forma, considere o jogo abaixo.

Jogo Campo Minado onde as células podem ser interpretadas como minas.

Nossa IA construiria a frase {E, F, H} = 3. Intuitivamente, podemos inferir que todos os elementos E, F e H são minas. De forma mais geral, sempre que o número de elementos cellsfor igual ao número de countelementos dessa frase, sabemos que todos os elementos dessa frase cellsdevem ser minas.

Em geral, só queremos que nossas frases se refiram a coisas cellsque ainda não sabemos se são seguras ou minas. Isso significa que, assim que soubermos se uma célula é uma mina ou não, podemos atualizar nossas frases para simplificá-las e, potencialmente, tirar novas conclusões.

Por exemplo, se nossa IA conhecesse a frase "C {A, B, C} = 2está seguro", ainda não teríamos informações suficientes para concluir nada. Mas se nos dissessem que C estava seguro, poderíamos remover "C" Cda frase por completo, ficando apenas com a frase "C está seguro" {A, B} = 2(o que, aliás, nos permite tirar algumas novas conclusões).

Da mesma forma, se nossa IA conhecesse a frase "A {A, B, C} = 2, e nos fosse dito que C é uma mina", poderíamos remover C" da frase e diminuir o valor de count(já que C era uma mina que contribuiu para essa contagem), resultando na frase " {A, B} = 1A , B , C ". Isso é lógico: se dois entre A, B e C são minas, e sabemos que C é uma mina, então, entre A e B, exatamente um deles deve ser uma mina.

Se quisermos ser ainda mais espertos, há um último tipo de inferência que podemos fazer.

Jogo Campo Minado onde a inferência por subconjuntos é possível.

Considere apenas as duas frases que nossa IA reconheceria com base na célula central superior e na célula central inferior. Da célula central superior, temos {A, B, C} = 1. Da célula central inferior, temos {A, B, C, D, E} = 2. Logicamente, poderíamos então inferir um novo conhecimento: {D, E} = 1. Afinal, se dois de A, B, C, D e E são minas, e apenas um de A, B e C é uma mina, então é lógico que exatamente um de D e E deve ser a outra mina.

De forma mais geral, sempre que tivermos duas frases set1 = count1, set2 = count2onde set1é um subconjunto de set2, podemos construir a nova frase set2 - set1 = count2 - count1. Considere o exemplo acima para garantir que você entenda por que isso é verdade.

Assim, usando esse método de representação do conhecimento, podemos escrever um agente de IA capaz de coletar informações sobre o tabuleiro do Campo Minado e, com sorte, selecionar células que ele sabe serem seguras!

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/1/minesweeper.zip e descompacte-o.
Uma vez no diretório do projeto, execute o comando pip3 install -r requirements.txtpara instalar o pacote Python necessário ( pygame) para este projeto, caso ainda não o tenha instalado.
Entendimento
Este projeto contém dois arquivos principais: `game.json` runner.pye ` minesweeper.pygame.json`. minesweeper.pyO arquivo `game.json` contém toda a lógica do jogo em si e também a lógica para a IA jogar. O arquivo `game.json` runner.pyjá foi implementado e contém todo o código para executar a interface gráfica do jogo. Depois de concluir todas as funções necessárias em `game.json` minesweeper.py, você poderá executar ` python runner.pygame.json` para jogar Campo Minado (ou deixar a IA jogar por você)!

Vamos analisar minesweeper.pyo que está disponível. Há três classes definidas neste arquivo: `Playing` Minesweeper, que lida com a jogabilidade; `Playing` Sentence, que representa uma sentença lógica contendo um conjunto de valores cellse uma condição count; e `Playing` MinesweeperAI, que lida com a inferência de quais movimentos fazer com base no conhecimento prévio.

A Minesweeperclasse já foi totalmente implementada para você. Observe que cada célula é um par (i, j)onde ié o número da linha (variando de 0a height - 1) e jé o número da coluna (variando de 0a width - 1).

A Sentenceclasse será usada para representar sentenças lógicas no formato descrito na seção "Contexto". Cada sentença contém um conjunto de cellscélulas e uma countlista de quantas dessas células são minas. A classe também contém funções known_minespara known_safesdeterminar se alguma das células na sentença é conhecida por ser uma mina ou por ser segura. Ela também contém funções mark_minepara mark_safeatualizar uma sentença em resposta a novas informações sobre uma célula.

Por fim, a MinesweeperAIturma implementará uma IA capaz de jogar Campo Minado. A classe da IA ​​mantém o controle de diversos valores. `cells` self.moves_madecontém um conjunto de todas as células já clicadas, para que a IA saiba que não deve selecioná-las novamente. `cells` self.minescontém um conjunto de todas as células sabidamente minas. `cells` self.safescontém um conjunto de todas as células sabidamente seguras. E `cells` self.knowledgecontém uma lista de todos os Sentencevalores que a IA sabe serem verdadeiros.

A mark_minefunção adiciona uma célula ao arquivo self.mines, para que a IA saiba que se trata de uma mina. Ela também percorre todas as frases no arquivo da IA knowledge​​e informa a cada frase que a célula é uma mina, para que a frase possa se atualizar de acordo, caso contenha informações sobre essa mina. A mark_safefunção faz o mesmo, mas para células seguras.

As funções restantes, add_knowledge, make_safe_move, e make_random_move, ficam a seu critério!

Especificação
Complete as implementações da Sentenceclasse e da MinesweeperAIclasse em minesweeper.py.

Na Sentenceaula, complete as implementações de known_mines, known_safes, mark_mine, e mark_safe.

A known_minesfunção deve retornar um conjunto de todas as células self.cellsque são conhecidas por serem minas.
A known_safesfunção deve retornar um conjunto de todas as células self.cellsque são conhecidas por serem seguras.
A mark_minefunção deve primeiro verificar se cellé uma das células incluídas na frase.
Se cellestiver na frase, a função deve atualizar a frase para que cellnão esteja mais presente, mas ainda represente uma frase logicamente correta, visto que cellse sabe que é uma mina.
Se cellnão estiver na frase, nenhuma ação é necessária.
A mark_safefunção deve primeiro verificar se cellé uma das células incluídas na frase.
Se ` cellis` estiver na frase, a função deve atualizar a frase para que ` cellis` não esteja mais presente, mas ainda represente uma frase logicamente correta, visto que `is` cellé conhecido por ser seguro.
Se cellnão estiver na frase, nenhuma ação é necessária.
Na MinesweeperAIaula, complete as implementações de add_knowledge, make_safe_move, e make_random_move.

add_knowledgedeve aceitar um cell(representado como uma tupla (i, j)) e seu correspondente count, e atualizar self.mines, self.safes, self.moves_made, e self.knowledgecom qualquer nova informação que a IA possa inferir, dado que cellse sabe que é uma célula segura com countminas vizinhas.
A função deve marcar isso cellcomo uma das jogadas feitas no jogo.
A função deve marcar a cellcélula como segura, atualizando celltambém quaisquer frases que a contenham.
A função deve adicionar uma nova frase à base de conhecimento da IA, com base nos valores de celle count, para indicar que countdos cellvizinhos de são minas. Certifique-se de incluir na frase apenas as células cujo estado ainda não foi determinado.
Se, com base em qualquer uma das frases em self.knowledge, novas células puderem ser marcadas como seguras ou como minas, então a função deverá fazê-lo.
Se, com base em alguma das frases em self.knowledge, novas frases puderem ser inferidas (usando o método de subconjunto descrito na seção Antecedentes), essas frases também deverão ser adicionadas à base de conhecimento.
Observe que, sempre que você fizer alguma alteração no conhecimento da sua IA, poderá ser possível extrair novas inferências que não eram possíveis antes. Certifique-se de adicionar essas novas inferências à base de conhecimento, se possível.
make_safe_movedeve retornar um movimento (i, j)que seja reconhecidamente seguro.
A jogada devolvida deve ser comprovadamente segura e não pode ser uma jogada já realizada.
Se não for possível garantir uma movimentação segura, a função deve retornar None.
A função não deve modificar self.moves_made, self.mines, self.safes, ou self.knowledge.
make_random_movedeve retornar um movimento aleatório (i, j).
Essa função será chamada se uma jogada segura não for possível: se a IA não souber para onde se mover, ela escolherá se mover aleatoriamente.
A mudança não deve ser uma mudança que já tenha sido feita.
A jogada não deve ser uma jogada que se saiba ser uma armadilha.
Se não forem possíveis tais movimentos, a função deverá retornar None.
Dicas
Certifique-se de ter lido atentamente a seção "Contexto" para entender como o conhecimento é representado nesta IA e como a IA pode fazer inferências.
Se você não se sente tão à vontade com a programação orientada a objetos, a documentação do Python sobre classes pode ser útil.
Você pode encontrar algumas setoperações comuns na documentação do Python sobre conjuntos .
Ao implementar known_minese known_safesdurante a Sentenceaula, considere: em que circunstâncias você sabe com certeza que as células de uma frase são seguras? Em que circunstâncias você sabe com certeza que as células de uma frase são minas?
add_knowledgeEssa função realiza bastante trabalho e provavelmente será a mais longa que você escreverá para este projeto. Implementar o comportamento dela passo a passo provavelmente será útil.
Fique à vontade para adicionar novos métodos a qualquer uma das classes, se desejar, mas não deve modificar as definições ou os argumentos de nenhuma das funções existentes.
Ao executar sua IA (clicando em “Jogada da IA”), observe que ela nem sempre vencerá! Haverá casos em que a IA precisará adivinhar, pois não possui informações suficientes para fazer uma jogada segura. Isso é esperado. runner.pyO comando exibirá se a IA está fazendo uma jogada que considera segura ou se está fazendo uma jogada aleatória.
Tenha cuidado para não modificar um conjunto enquanto estiver iterando sobre ele. Fazer isso pode resultar em erros!
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/minesweeper
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 minesweeper.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/minesweeper
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/minesweeper.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)