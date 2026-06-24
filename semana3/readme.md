projeto = Palavras cruzadas

A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para gerar palavras cruzadas.

$ python generate.py data/structure1.txt data/words1.txt output.png
██████████████
███████M████R█
█INTELLIGENCE█
█N█████N████S█
█F██LOGIC███O█
█E█████M████L█
█R███SEARCH█V█
███████X████E█
██████████████
Palavras cruzadas

Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Como você poderia gerar uma palavra cruzada? Dada a estrutura de uma palavra cruzada (ou seja, quais quadrados da grade devem ser preenchidos com uma letra) e uma lista de palavras para usar, o problema se torna escolher quais palavras devem preencher cada sequência vertical ou horizontal de quadrados. Podemos modelar esse tipo de problema como um problema de satisfação de restrições. Cada sequência de quadrados é uma variável, para a qual precisamos decidir seu valor (qual palavra no conjunto de palavras possíveis preencherá essa sequência). Considere a seguinte estrutura de palavra cruzada.

Estrutura da Palavra Cruzada

Nessa estrutura, temos quatro variáveis, representando as quatro palavras que precisamos preencher nesta cruzadinha (cada uma indicada por um número na imagem acima). Cada variável é definida por quatro valores: a linha em que começa (seu ivalor), a coluna em que começa (seu jvalor), a direção da palavra (vertical ou horizontal) e o comprimento da palavra. A variável 1, por exemplo, seria representada por uma linha de 1(considerando 0a contagem indexada de cima para baixo), uma coluna de 1(também considerando 0a contagem indexada da esquerda para a direita), uma direção de acrosse um comprimento de 4.

Como em muitos problemas de satisfação de restrições, essas variáveis ​​possuem restrições unárias e binárias. A restrição unária de uma variável é dada pelo seu comprimento. Para a Variável 1, por exemplo, o valor BYTEsatisfaria a restrição unária, mas o valor BITnão (possui o número incorreto de letras). Quaisquer valores que não satisfaçam as restrições unárias de uma variável podem, portanto, ser removidos imediatamente do domínio da variável.

As restrições binárias de uma variável são dadas pela sua sobreposição com variáveis ​​vizinhas. A variável 1 tem uma única vizinha: a variável 2. A variável 2 tem duas vizinhas: a variável 1 e a variável 3. Para cada par de variáveis ​​vizinhas, essas variáveis ​​compartilham uma sobreposição: um único quadrado que é comum a ambas. Podemos representar essa sobreposição como o índice do caractere na palavra de cada variável que deve ser o mesmo caractere. Por exemplo, a sobreposição entre a variável 1 e a variável 2 pode ser representada pelo par (a, b) (1, 0), o que significa que o caractere da variável 1 no índice 1 deve necessariamente ser o mesmo que o caractere da variável 2 no índice 0 (assumindo indexação a partir de 0, novamente). A sobreposição entre a variável 2 e a variável 3 seria, portanto, representada pelo par (a, b) (3, 1): o caractere 3 do valor da variável 2 deve ser o mesmo que o caractere 1 do valor da variável 3.

Para este problema, adicionaremos a restrição adicional de que todas as palavras devem ser diferentes: a mesma palavra não deve ser repetida várias vezes no quebra-cabeça.

O desafio que temos pela frente, então, é escrever um programa para encontrar uma atribuição satisfatória: uma palavra diferente (de uma lista de vocabulário fornecida) para cada variável, de forma que todas as restrições unárias e binárias sejam atendidas.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/3/crossword.zip e descompacte-o.
Entendimento
Este projeto contém dois arquivos Python: `python.py` crossword.pye `python.py` generate.py. O primeiro já foi escrito completamente para você, enquanto o segundo contém algumas funções que você precisa implementar.

Primeiro, vamos dar uma olhada em crossword.py. Este arquivo define duas classes, Variable(para representar uma variável em um quebra-cabeça de palavras cruzadas) e Crossword(para representar o próprio quebra-cabeça).

Observe que, para criar um Variable, devemos especificar quatro valores: sua linha i, sua coluna j, sua direção (seja a constante Variable.ACROSSou a constante Variable.DOWN) e seu comprimento.

A Crosswordclasse requer dois valores para criar um novo jogo de palavras cruzadas: um structure_fileque define a estrutura do jogo (o _caractere `\` representa células em branco, qualquer outro caractere representa células que não serão preenchidas) e um words_fileque define uma lista de palavras (uma em cada linha) para o vocabulário do jogo. Três exemplos de cada um desses arquivos podem ser encontrados no datadiretório do projeto, e você também pode criar os seus próprios.

Note, em particular, que para qualquer objeto de palavras cruzadas crossword, armazenamos os seguintes valores:

crossword.heighté um número inteiro que representa a altura do jogo de palavras cruzadas.
crossword.widthé um número inteiro que representa a largura da cruzadinha.
crossword.structureé uma lista bidimensional que representa a estrutura do quebra-cabeça. Para qualquer linha ie coluna válidas j, crossword.structure[i][j]será Truese a célula estiver em branco (um caractere deve ser preenchido ali) e será Falsecaso contrário (nenhum caractere deve ser preenchido nessa célula).
crossword.wordsÉ um conjunto de todas as palavras que devem ser usadas para montar o quebra-cabeça de palavras cruzadas.
crossword.variablesé um conjunto de todas as variáveis ​​do quebra-cabeça (cada uma é um Variableobjeto).
crossword.overlapsé um dicionário que mapeia um par de variáveis ​​para sua sobreposição. Para quaisquer duas variáveis ​​distintas v1e v2, crossword.overlaps[v1, v2]será Nonese as duas variáveis ​​não tiverem sobreposição, e será um par de inteiros (i, j)se as variáveis ​​tiverem sobreposição. O par (i, j)deve ser interpretado como significando que o i-ésimo caractere do v1valor de 'a' deve ser o mesmo que o j-ésimo caractere do v2valor de 'b'.
Os objetos de palavras cruzadas também suportam um método neighborsque retorna todas as variáveis ​​que se sobrepõem a uma determinada variável. Ou seja, crossword.neighbors(v1)retornará um conjunto de todas as variáveis ​​que são vizinhas da variável v1.

Em seguida, observe o exemplo generate.py. Aqui, definimos uma classe CrosswordCreatorque usaremos para resolver a palavra cruzada. Quando um CrosswordCreatorobjeto é criado, ele recebe uma crosswordpropriedade que deve ser um Crosswordobjeto (e, portanto, possui todas as propriedades descritas acima). Cada CrosswordCreatorobjeto também recebe uma domainspropriedade: um dicionário que mapeia variáveis ​​para um conjunto de palavras possíveis que a variável pode assumir como valor. Inicialmente, esse conjunto de palavras é composto por todas as palavras do nosso vocabulário, mas em breve escreveremos funções para restringir esses domínios.

Também definimos algumas funções para ajudar você a testar seu código: ` printcrossword_print` imprimirá no terminal uma representação do seu quebra-cabeça de palavras cruzadas para uma determinada tarefa (cada tarefa, nesta função e em outros lugares, é um dicionário que mapeia variáveis ​​às suas palavras correspondentes). `image_file` save, por sua vez, gerará um arquivo de imagem correspondente a uma determinada tarefa (você precisará criar um arquivo de imagem, pip3 install Pillowcaso ainda não o tenha feito, para usar esta função). ` letter_gridcharacters_list` é uma função auxiliar usada por `crossword_print` printe save`crossword_list` que gera uma lista 2D de todos os caracteres em suas posições apropriadas para uma determinada tarefa: provavelmente você não precisará chamar esta função diretamente, mas fique à vontade para fazê-lo se desejar.

Por fim, observe a solvefunção. Essa função realiza três tarefas: primeiro, ela garante enforce_node_consistencya consistência dos nós no quebra-cabeça de palavras cruzadas, assegurando que todos os valores no domínio de uma variável satisfaçam as restrições unárias. Em seguida, a função garante ac3a consistência dos arcos, assegurando que as restrições binárias sejam satisfeitas. Finalmente, a função utiliza backtrackuma atribuição inicialmente vazia (o dicionário vazio dict()) para tentar calcular uma solução para o problema.

As funções enforce_node_consistency`__get__`, ac3`__set__` e `__set__` backtrack, no entanto, ainda não foram implementadas (entre outras funções). É aí que você entra!

Especificação
Complete a implementação de enforce_node_consistency, revise, ac3, assignment_complete, consistent, order_domain_values, selected_unassigned_variable, e backtrackpara generate.pyque sua IA gere palavras cruzadas completas, se possível.

A enforce_node_consistencyfunção deve ser atualizada self.domainsde forma que cada variável seja consistente com o nó.

Lembre-se de que a consistência de um nó é alcançada quando, para cada variável, cada valor em seu domínio é consistente com as restrições unárias da variável. No caso de uma palavra cruzada, isso significa garantir que cada valor no domínio de uma variável tenha o mesmo número de letras que o comprimento da variável.
Para remover um valor xdo domínio de uma variável v, já que self.domainsé um dicionário que mapeia variáveis ​​para conjuntos de valores, você pode chamar self.domains[v].remove(x).
Esta função não requer nenhum valor de retorno.
A revisefunção deve tornar a variável xarc consistente com a variável y.

xe yambos serão Variableobjetos que representam variáveis ​​no quebra-cabeça.
Lembre-se de que xé consistente com arco yquando todo valor no domínio de xtem um valor possível no domínio de yque não causa conflito. (Um conflito no contexto da cruzadinha é um quadrado para o qual duas variáveis ​​discordam sobre qual valor de caractere ele deve assumir.)
Para tornar xo arco consistente com y, você precisará remover qualquer valor do domínio de xque não tenha um valor correspondente possível no domínio de y.
Lembre-se de que você pode acessar os dados self.crossword.overlapspara obter a sobreposição, se houver, entre duas variáveis.
O domínio ydeve permanecer inalterado.
A função deve retornar verdadeiro Truese uma revisão foi feita no domínio de x; deve retornar falso Falsese nenhuma revisão foi feita.
A ac3função deve, utilizando o algoritmo AC3, impor a consistência de arcos ao problema. Lembre-se de que a consistência de arcos é alcançada quando todos os valores no domínio de cada variável satisfazem as restrições binárias dessa variável.

Lembre-se de que o algoritmo AC3 mantém uma fila de arcos para processar. Esta função recebe um argumento opcional chamado `arcs` arcs, que representa uma lista inicial de arcos a serem processados. Se `arcs` arcsfor `NULL` None, sua função deve começar com uma fila inicial contendo todos os arcos do problema. Caso contrário, seu algoritmo deve começar com uma fila inicial contendo apenas os arcos presentes na lista arcs(onde cada arco é uma tupla (x, y)composta por uma variável `arc` xe uma variável diferente `arc` y).
Lembre-se de que, para implementar o AC3, você revisará cada arco na fila um de cada vez. No entanto, sempre que fizer uma alteração em um domínio, poderá ser necessário adicionar arcos adicionais à sua fila para garantir que os outros arcos permaneçam consistentes.
Você pode achar útil chamar a revisefunção em sua implementação de ac3.
Se, no processo de aplicação da consistência de arco, você remover todos os valores restantes de um domínio, retorne False(isso significa que é impossível resolver o problema, pois não há mais valores possíveis para a variável). Caso contrário, retorne True.
Você não precisa se preocupar em garantir a unicidade das palavras nesta função (você implementará essa verificação na consistentfunção).
A assignment_completefunção deve (como o nome sugere) verificar se um determinado item assignmentestá completo.

Um assignmentdicionário é aquele em que as chaves são Variableobjetos e os valores são strings que representam as palavras que essas variáveis ​​assumirão.
Uma tarefa é considerada completa se todas as variáveis ​​da palavra cruzada receberem um valor (independentemente de qual seja esse valor).
A função deve retornar `true` Truese a atribuição estiver completa e `false` Falsecaso contrário.
A consistentfunção deve verificar se um determinado valor assignmenté consistente.

Um assignmentdicionário é aquele em que as chaves são Variableobjetos e os valores são strings que representam as palavras que essas variáveis ​​assumirão. Observe que a tarefa pode não estar completa: nem todas as variáveis ​​estarão necessariamente presentes no exercício.
Uma atribuição é consistente se satisfizer todas as restrições do problema: ou seja, todos os valores são distintos, cada valor tem o comprimento correto e não há conflitos entre variáveis ​​vizinhas.
A função deve retornar Truese a atribuição for consistente e retornar Falsecaso contrário.
A order_domain_valuesfunção deve retornar uma lista de todos os valores no domínio de var, ordenados de acordo com a heurística dos valores menos restritivos.

varserá um Variableobjeto, representando uma variável no quebra-cabeça.
Lembre-se de que a heurística dos valores menos restritivos é calculada como o número de valores descartados para variáveis ​​vizinhas não atribuídas. Ou seja, se atribuir varum valor específico a uma variável resultar na eliminação de npossíveis escolhas para variáveis ​​vizinhas, você deve ordenar seus resultados em ordem crescente de valor n.
Note que qualquer variável presente assignmentjá possui um valor e, portanto, não deve ser contabilizada ao calcular o número de valores descartados para variáveis ​​vizinhas não atribuídas.
Para valores de domínio que eliminam o mesmo número de opções possíveis para variáveis ​​vizinhas, qualquer ordenação é aceitável.
Lembre-se de que você pode acessar os dados self.crossword.overlapspara obter a sobreposição, se houver, entre duas variáveis.
Pode ser útil implementar essa função primeiro retornando uma lista de valores em qualquer ordem (que ainda deve gerar palavras cruzadas corretas). Depois que seu algoritmo estiver funcionando, você pode verificar se os valores estão sendo retornados na ordem correta.
Pode ser útil criar sortuma lista de acordo com um critério específico key: o Python contém algumas funções úteis para isso.
A select_unassigned_variablefunção deve retornar uma única variável no jogo de palavras cruzadas que ainda não foi atribuída por assignment, de acordo com a heurística do valor mínimo restante e, em seguida, a heurística do grau.

Um assignmentdicionário é aquele em que as chaves são Variableobjetos e os valores são strings que representam as palavras que essas variáveis ​​assumirão. Você pode assumir que a tarefa não estará completa: nem todas as variáveis ​​estarão presentes no trabalho.
Sua função deve retornar um Variableobjeto. Você deve retornar a variável com o menor número de valores restantes em seu domínio. Se houver um empate entre variáveis, você deve escolher aquela que possui o maior grau (ou seja, o maior número de vizinhos). Se houver empate em ambos os casos, você pode escolher arbitrariamente entre as variáveis ​​empatadas.
Pode ser útil implementar essa função inicialmente retornando qualquer variável não atribuída (que ainda deve gerar palavras cruzadas corretas). Depois que seu algoritmo estiver funcionando, você pode verificar se está retornando uma variável de acordo com a heurística.
Pode ser útil criar sortuma lista de acordo com um critério específico key: o Python contém algumas funções úteis para isso.
A backtrackfunção deve aceitar uma atribuição parcial assignmentcomo entrada e, usando busca com retrocesso, retornar uma atribuição completa e satisfatória de variáveis ​​a valores, se possível.

Um assignmentdicionário é aquele em que as chaves são Variableobjetos e os valores são strings que representam as palavras que essas variáveis ​​assumirão. A atribuição de entrada pode não estar completa (nem todas as variáveis ​​terão necessariamente valores).
Se for possível gerar uma cruzadinha satisfatória, sua função deve retornar a atribuição completa: um dicionário onde cada variável é uma chave e o valor é a palavra que a variável deve assumir. Se nenhuma atribuição satisfatória for possível, a função deve retornar None.
Se desejar, você pode descobrir que seu algoritmo é mais eficiente se intercalar a busca com a inferência (por exemplo, mantendo a consistência de arcos a cada nova atribuição). Isso não é obrigatório, mas é permitido, desde que sua função ainda produza resultados corretos. (É por esse motivo que a ac3função permite um arcsargumento, caso você queira começar com uma fila de arcos diferente.)
Você não deve modificar nada generate.pyalém das funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar `python3` numpyou pandas`python4`, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros. Você não deve modificar nada em `python3` crossword.py.

Dicas
Para ` order_domain_valuesx` e `y` select_unassigned_variable, pode ser útil implementá-los primeiro sem se preocupar com as heurísticas e, em seguida, adicionar as heurísticas posteriormente. Seu algoritmo ainda funcionará: ele apenas poderá acabar explorando mais atribuições do que o necessário antes de encontrar uma solução.
Para executar seu programa, você pode usar um comando como `python3` python generate.py data/structure1.txt data/words1.txt, especificando um arquivo de estrutura e um arquivo de palavras. Se uma atribuição for possível, você verá a atribuição resultante impressa. Você também pode adicionar um argumento de linha de comando para um arquivo de imagem, como por exemplo python generate.py data/structure1.txt data/words1.txt output.png, executando `python3`, para gerar uma representação em imagem do quebra-cabeça de palavras resultante.
A Crosswordclasse possui uma neighborsfunção que você pode usar para acessar todos os vizinhos (ou seja, variáveis ​​sobrepostas) de uma variável específica. Sinta-se à vontade para usá-la sempre que precisar determinar os vizinhos de uma determinada variável!
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/crossword
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 generate.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/crossword
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/crossword.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)