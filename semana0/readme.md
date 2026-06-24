Projeto 1 = Graus

A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Escreva um programa que determine quantos "graus de separação" separam dois atores.

$ python degrees.py large
Loading data...
Data loaded.
Name: Emma Watson
Name: Jennifer Lawrence
3 degrees of separation.
1: Emma Watson and Brendan Gleeson starred in Harry Potter and the Order of the Phoenix
2: Brendan Gleeson and Michael Fassbender starred in Trespass Against Us
3: Michael Fassbender and Jennifer Lawrence starred in X-Men: First Class
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Segundo o jogo "Seis Graus de Separação de Kevin Bacon" , qualquer pessoa na indústria cinematográfica de Hollywood pode ser conectada a Kevin Bacon em seis passos, onde cada passo consiste em encontrar um filme em que ambos os atores atuaram.

Neste problema, estamos interessados ​​em encontrar o caminho mais curto entre quaisquer dois atores, escolhendo uma sequência de filmes que os conecte. Por exemplo, o caminho mais curto entre Jennifer Lawrence e Tom Hanks é 2: Jennifer Lawrence está conectada a Kevin Bacon por ambos terem estrelado "X-Men: Primeira Classe", e Kevin Bacon está conectado a Tom Hanks por ambos terem estrelado "Apollo 13".

Podemos formular isso como um problema de busca: nossos estados são pessoas. Nossas ações são filmes, que nos levam de um ator a outro (é verdade que um filme pode nos levar a vários atores diferentes, mas isso não é um problema para esta questão). Nosso estado inicial e estado objetivo são definidos pelas duas pessoas que estamos tentando conectar. Usando a busca em largura, podemos encontrar o caminho mais curto de um ator a outro.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/0/degrees.zip e descompacte-o.
Entendimento
O código de distribuição contém dois conjuntos de arquivos de dados CSV: um conjunto no largediretório e outro no smalldiretório. Cada um contém arquivos com os mesmos nomes e a mesma estrutura, mas smallcom um conjunto de dados muito menor para facilitar os testes e a experimentação.

Cada conjunto de dados consiste em três arquivos CSV. Um arquivo CSV, para quem não está familiarizado, é simplesmente uma forma de organizar dados em um formato baseado em texto: cada linha corresponde a uma entrada de dados, com vírgulas na linha separando os valores dessa entrada.

Abra small/people.csv. Você verá que cada pessoa tem um ID único id, correspondente ao seu perfil idno banco de dados do IMDbname . Elas também têm um nome e um birthano.

Em seguida, abra o arquivo small/movies.csv. Você verá que cada filme também possui um ID único id, além de um nome titlee do país yearem que o filme foi lançado.

Agora, abra o small/stars.csvarquivo. Este arquivo estabelece uma relação entre as pessoas em people.csve os filmes em movies.csv. Cada linha é um par de um person_idvalor e movie_idum valor. A primeira linha (ignorando o cabeçalho), por exemplo, afirma que a pessoa com ID 102 estrelou o filme com ID 104257. Comparando isso com people.csve movies.csv, você verá que esta linha indica que Kevin Bacon estrelou o filme “Questão de Honra” (A Few Good Men).

A seguir, observe o código degrees.py. No topo, várias estruturas de dados são definidas para armazenar informações dos arquivos CSV. O namesdicionário permite buscar uma pessoa pelo nome: ele mapeia nomes para um conjunto de IDs correspondentes (pois é possível que vários atores tenham o mesmo nome). O peopledicionário mapeia o ID de cada pessoa para outro dicionário com valores para o nome name, birthano e o conjunto de todos os filmes em que a pessoa moviesatuou. E o moviesdicionário mapeia o ID de cada filme para outro dicionário com valores para o título title, a data de lançamento yeare o conjunto de todos os filmes em que o filme atuou stars. A load_datafunção carrega os dados dos arquivos CSV nessas estruturas de dados.

A mainfunção neste programa primeiro carrega os dados na memória (o diretório de onde os dados são carregados pode ser especificado por um argumento de linha de comando). Em seguida, a função solicita ao usuário que digite dois nomes. A person_id_for_namefunção recupera o ID de qualquer pessoa (e lida com a solicitação ao usuário para esclarecer o nome, caso haja várias pessoas com o mesmo nome). A função então chama a shortest_pathfunção para calcular o caminho mais curto entre as duas pessoas e imprime o caminho.

A shortest_pathfunção, no entanto, permanece sem implementação. É aí que você entra!

Especificação
Complete a implementação da shortest_pathfunção de forma que ela retorne o caminho mais curto da pessoa com o id sourcepara a pessoa com o id target.

Supondo que exista um caminho do ponto de origem sourceao destino target, sua função deve retornar uma lista, onde cada item da lista é o próximo (movie_id, person_id)par no caminho entre a origem e o destino. Cada par deve ser uma tupla de duas strings.
Por exemplo, se o valor de retorno shortest_pathfosse [(1, 2), (3, 4)], isso significaria que a fonte estrelou o filme 1 com a pessoa 2, a pessoa 2 estrelou o filme 3 com a pessoa 4 e a pessoa 4 é o alvo.
Se existirem vários caminhos de comprimento mínimo da origem ao destino, sua função pode retornar qualquer um deles.
Se não houver caminho possível entre dois atores, sua função deve retornar None.
Você pode chamar a neighbors_for_personfunção, que aceita o ID de uma pessoa como entrada e retorna um conjunto de (movie_id, person_id)pares com todas as pessoas que atuaram em um filme com determinada pessoa.
Você não deve modificar nada no arquivo além da shortest_pathfunção, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python.

Dicas
Embora a implementação da busca na aula verifique a existência de um objetivo quando um nó é removido da fronteira, você pode melhorar a eficiência da sua busca verificando a existência de um objetivo à medida que os nós são adicionados à fronteira: se você detectar um nó objetivo, não precisa adicioná-lo à fronteira, você pode simplesmente retornar a solução imediatamente.
Fique à vontade para usar e adaptar qualquer código dos exemplos das aulas. Já fornecemos um arquivo util.pycontendo as implementações das aulas para Node, StackFrontier, e QueueFrontier, que você pode usar (e modificar, se quiser).
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/degrees
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 degrees.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/degrees
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/degrees.

Se você enviar seu código diretamente usando o Git, em vez do Git submit50, não inclua os diretórios `/etc/github` largeou `/etc/ smallgithub` como parte do seu envio. submit50O Git irá excluí-los automaticamente. Você deve incluir apenas os arquivos que você realmente precisa modificar, conforme especificado acima.

O trabalho deve ser avaliado em até cinco minutos. Depois, você pode acessar https://cs50.me/cs50ai para ver seu progresso!



Projeto 2 = Jogo da Velha
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Utilizando o método Minimax, implemente uma IA para jogar Jogo da Velha de forma otimizada.

Jogo da Velha

Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/0/tictactoe.zip e descompacte-o.
Uma vez no diretório do projeto, execute pip3 install -r requirements.txtpara instalar o pacote Python necessário ( pygame) para este projeto.
Entendimento
Este projeto contém dois arquivos principais: `game.json` runner.pye ` tictactoe.pygame.json`. tictactoe.pyO arquivo `game.json` contém toda a lógica para jogar e para fazer as jogadas ideais. O arquivo ` runner.pygame.json` já foi implementado e contém todo o código para executar a interface gráfica do jogo. Depois de concluir todas as funções necessárias em `game.json` tictactoe.py, você poderá executar `game.json` python runner.pypara jogar contra a IA!

Vamos começar tictactoe.pypor entender o que está disponível. Primeiro, definimos três variáveis: X, O, e EMPTY, para representar os movimentos possíveis do tabuleiro.

A função initial_stateretorna o estado inicial do tabuleiro. Para este problema, optamos por representar o tabuleiro como uma lista de três listas (representando as três linhas do tabuleiro), onde cada lista interna contém três valores que são X, O, ou EMPTY. A seguir, apresentamos funções que deixamos para você implementar!

Especificação
Complete as implementações de player, actions, result, winner, terminal, utility, e minimax.

A playerfunção deve receber um boardestado como entrada e retornar qual jogador está na vez ( Xou O).
No estado inicial do jogo, Xo jogador inicia a jogada. Posteriormente, os jogadores alternam a cada jogada adicional.
Qualquer valor de retorno é aceitável se uma placa de terminal for fornecida como entrada (ou seja, o jogo já terminou).
A actionsfunção deve retornar uma lista setde todas as ações possíveis que podem ser tomadas em um determinado tabuleiro.
Cada ação deve ser representada como uma tupla (i, j)onde icorresponde à linha do movimento ( 0, 1, ou 2) e jcorresponde a qual célula na linha corresponde ao movimento (também 0, 1, ou 2).
Os movimentos possíveis são quaisquer células no tabuleiro que ainda não tenham um Xou um Onelas.
Qualquer valor de retorno é aceitável se uma placa de terminais for fornecida como entrada.
A resultfunção recebe um ` boarda` e um `b` actioncomo entrada e deve retornar um novo estado do tabuleiro, sem modificar o tabuleiro original.
Se actionnão for uma ação válida para o conselho, seu programa deve gerar uma exceção .
O estado do tabuleiro retornado deve ser o tabuleiro que resultaria de se pegar o tabuleiro de entrada original e permitir que o jogador cuja vez é jogar faça seu movimento na célula indicada pela ação de entrada.
É importante que o tabuleiro original permaneça inalterado, visto que o Minimax exigirá a consideração de diversos estados do tabuleiro durante seu cálculo. Isso significa que simplesmente atualizar uma célula boardnão é uma implementação correta da resultfunção. Provavelmente, você precisará fazer uma cópia completa do tabuleiro antes de realizar qualquer alteração.
A winnerfunção deve aceitar um boardvalor como entrada e retornar o vencedor da rodada, caso exista.
Se o jogador X venceu a partida, sua função deve retornar X. Se o jogador O venceu a partida, sua função deve retornar O.
É possível vencer o jogo com três movimentos consecutivos na horizontal, vertical ou diagonal.
Você pode assumir que haverá no máximo um vencedor (ou seja, nenhum tabuleiro jamais terá ambos os jogadores com três em linha, já que isso seria um estado inválido do tabuleiro).
Se não houver vencedor no jogo (seja porque o jogo está em andamento, seja porque terminou em empate), a função deve retornar None.
A terminalfunção deve aceitar um boardvalor como entrada e retornar um valor booleano indicando se o jogo terminou.
Se o jogo terminar, seja porque alguém ganhou ou porque todas as células foram preenchidas sem que ninguém ganhasse, a função deve retornar True.
Caso contrário, a função deve retornar Falsese o jogo ainda estiver em andamento.
A utilityfunção deve aceitar um terminal boardcomo entrada e retornar a utilidade da placa.
Se X venceu o jogo, a utilidade é 1. Se O venceu o jogo, a utilidade é -1. Se o jogo terminou empatado, a utilidade é 0.
Você pode assumir utilityque só será chamado se boardfor .terminal(board)True
A minimaxfunção deve receber um valor boardcomo entrada e retornar a jogada ideal para o jogador realizar naquele tabuleiro.
A jogada retornada deve ser a ação ótima (i, j)dentre as ações permitidas no tabuleiro. Se várias jogadas forem igualmente ótimas, qualquer uma delas é aceitável.
Se for boarduma placa de terminais, a minimaxfunção deve retornar None.
Para todas as funções que aceitam um `a` boardcomo entrada, você pode assumir que se trata de um tabuleiro válido (ou seja, uma lista contendo três linhas, cada uma com três valores de `a` X, O`b` ou ` EMPTYc`). Você não deve modificar as declarações de função fornecidas (a ordem ou o número de argumentos de cada função).

Assim que todas as funções estiverem implementadas corretamente, você poderá executar o jogo python runner.pye jogar contra a IA. E, como o Jogo da Velha resulta em empate quando ambos os lados jogam de forma otimizada, você nunca deverá conseguir vencer a IA (embora, se você também não jogar de forma otimizada, ela possa te vencer!).

Dicas
Se você quiser testar suas funções em um arquivo Python diferente, você pode importá-las com linhas como from tictactoe import initial_state.
Fique à vontade para adicionar funções auxiliares adicionais tictactoe.py, desde que seus nomes não entrem em conflito com nomes de funções ou variáveis ​​já existentes no módulo.
A poda alfa-beta é opcional, mas pode tornar sua IA mais eficiente!
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/tictactoe
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 tictactoe.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/tictactoe
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/tictactoe.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)

O trabalho deve ser avaliado em até cinco minutos. Depois, você pode acessar https://cs50.me/cs50ai para ver seu progresso!