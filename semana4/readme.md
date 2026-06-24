projeto1 = Compras
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA para prever se os clientes de compras online concluirão uma compra.

$ python shopping.py shopping.csv
Correct: 4088
Incorrect: 844
True Positive Rate: 41.02%
True Negative Rate: 90.55%
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Quando os usuários fazem compras online, nem todos concluem uma compra. Na verdade, a maioria dos visitantes de um site de compras online provavelmente não finaliza a compra durante a sessão de navegação. No entanto, seria útil para um site de compras ser capaz de prever se um usuário pretende fazer uma compra ou não: talvez exibindo conteúdo diferente para o usuário, como uma oferta de desconto, caso o site acredite que ele não planeja concluir a compra. Como um site poderia determinar a intenção de compra de um usuário? É aí que entra o aprendizado de máquina.

Sua tarefa neste problema é construir um classificador de vizinhos mais próximos para resolvê-lo. Dadas informações sobre um usuário — quantas páginas ele visitou, se está comprando em um fim de semana, qual navegador está usando, etc. — seu classificador deverá prever se o usuário fará ou não uma compra. Seu classificador não será perfeitamente preciso — modelar o comportamento humano com perfeição é uma tarefa que vai muito além do escopo desta disciplina — mas deverá ser melhor do que uma escolha aleatória. Para treinar seu classificador, forneceremos dados de um site de compras com cerca de 12.000 sessões de usuários.

Como podemos medir a precisão de um sistema como este? Se tivermos um conjunto de dados de teste, podemos executar nosso classificador nesses dados e calcular a proporção de vezes que classificamos corretamente a intenção do usuário. Isso nos daria uma única porcentagem de precisão. Mas esse número pode ser um pouco enganoso. Imagine, por exemplo, que cerca de 15% de todos os usuários acabem concluindo uma compra. Um classificador que sempre previsse que o usuário não concluiria a compra teria, então, uma precisão de 85%: os únicos usuários classificados incorretamente seriam os 15% que concluem a compra. E embora 85% de precisão pareça muito bom, isso não parece ser um classificador muito útil.

Em vez disso, mediremos dois valores: sensibilidade (também conhecida como "taxa de verdadeiros positivos") e especificidade (também conhecida como "taxa de verdadeiros negativos"). A sensibilidade se refere à proporção de exemplos positivos que foram corretamente identificados: em outras palavras, a proporção de usuários que concluíram uma compra e que foram corretamente identificados. A especificidade se refere à proporção de exemplos negativos que foram corretamente identificados: neste caso, a proporção de usuários que não concluíram uma compra e que foram corretamente identificados. Portanto, nosso classificador "sempre chutar não" de antes teria especificidade perfeita (1,0), mas nenhuma sensibilidade (0,0). Nosso objetivo é construir um classificador que tenha um desempenho razoável em ambas as métricas.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/4/shopping.zip e descompacte-o.
Execute o comando pip3 install scikit-learnpara instalar o scikit-learnpacote, caso ele ainda não esteja instalado, pois você precisará dele para este projeto.
Entendimento
Primeiro, abra shopping.csvo conjunto de dados fornecido para este projeto. Você pode abri-lo em um editor de texto, mas talvez ache mais fácil compreendê-lo visualmente em um aplicativo de planilha como o Microsoft Excel, o Apple Numbers ou o Google Sheets.

Esta planilha representa cerca de 12.000 sessões de usuários, cada uma com uma linha. As seis primeiras colunas medem os diferentes tipos de páginas que os usuários visitaram durante a sessão: as colunas Administrative` Informational<tipo>`, `<tipo>` e ProductRelated`<tipo>` medem quantas páginas de cada tipo o usuário visitou, e suas _Durationcolunas correspondentes medem quanto tempo o usuário passou em cada uma delas. As colunas `<tipo>` BounceRates, ExitRates`<tipo>` e PageValues`<tipo>` contêm informações do Google Analytics sobre a página visitada pelo usuário. SpecialDay`<tipo>` é um valor que mede a proximidade da data da sessão do usuário a uma data especial (como o Dia dos Namorados ou o Dia das Mães). `< mês Month>` é a abreviação do mês da visita do usuário. ` <tipo>` OperatingSystems, `<tipo>` Browser, `<tipo> Region` e `<tipo>` TrafficTypesão números inteiros que descrevem informações sobre o próprio usuário. `<tipo>` VisitorTypeassume o valor ` Returning_Visitortrue` para visitantes recorrentes e outro valor de texto para visitantes não recorrentes. `<tipo>` Weekendé TRUE`false` ou `none`, FALSEdependendo se o usuário está visitando a página em um fim de semana ou não.

Talvez a coluna mais importante, porém, seja a última: a Revenuecoluna. Esta é a coluna que indica se o usuário finalmente fez uma compra ou não: TRUEse fez, FALSEse não fez. Esta é a coluna que gostaríamos de aprender a prever (o “rótulo”), com base nos valores de todas as outras colunas (a “evidência”).

A seguir, observe a função `loadData` shopping.py. Essa mainfunção carrega dados de uma planilha CSV chamando a load_datafunção `getData` e divide os dados em conjuntos de treinamento e teste. train_modelEm seguida, a função `train` é chamada para treinar um modelo de aprendizado de máquina com os dados de treinamento. O modelo é então usado para fazer previsões com base no conjunto de dados de teste. Finalmente, a evaluatefunção determina a sensibilidade e a especificidade do modelo, antes que os resultados sejam exibidos no terminal.

As funções load_data, train_model, e evaluateestão em branco. É aí que você entra!

Especificação
Conclua a implementação de load_data, train_model, e evaluateem shopping.py.

A load_datafunção deve aceitar um nome de arquivo CSV como argumento, abrir esse arquivo e retornar uma tupla (evidence, labels). evidence`evidence` deve ser uma lista de todas as evidências para cada um dos pontos de dados, e ` labelslabels` deve ser uma lista de todos os rótulos para cada ponto de dados.

Como você terá uma evidência e um rótulo para cada linha da planilha, o comprimento da evidencelista labelsdeve ser igual ao número de linhas na planilha CSV (excluindo a linha de cabeçalho). As listas devem ser ordenadas de acordo com a ordem em que os usuários aparecem na planilha. Ou seja, evidence[0]a primeira evidência deve ser referente ao primeiro usuário, e labels[0]o segundo rótulo deve ser referente ao segundo usuário.
Cada elemento da evidencelista deve ser, por sua vez, outra lista. A lista deve ter comprimento 17: o número de colunas na planilha, excluindo a última coluna (a coluna de rótulos).
Os valores em cada evidencelista devem estar na mesma ordem das colunas que aparecem na planilha de evidências. Você pode assumir que a ordem das colunas shopping.csvserá sempre apresentada nessa ordem.
Observe que, para construir um classificador de vizinhos mais próximos, todos os nossos dados precisam ser numéricos. Certifique-se de que seus valores sejam dos seguintes tipos:
Administrative, Informational, ProductRelated, Month, OperatingSystems, Browser, Region, TrafficType, VisitorTypee Weekenddevem ser todos do tipoint
Administrative_Duration, Informational_Duration, ProductRelated_Duration, BounceRates, ExitRates, PageValues, e SpecialDaydevem ser todos do tipo float.
Monthdeve ser 0para janeiro, 1para fevereiro, 2para março, etc., até 11dezembro.
VisitorTypeDeve servir tanto 1para visitantes que retornam quanto 0para visitantes que não retornam.
WeekendDeveria ser 1se o usuário visitou o site em um fim de semana e 0caso contrário.
Cada valor de ` labelsis` deve ser o número inteiro `is` 1, se o usuário concluiu a compra, ou ` 0is`, caso contrário.
Por exemplo, o valor da primeira lista de evidências deve ser [0, 0.0, 0, 0.0, 1, 0.0, 0.2, 0.2, 0.0, 0.0, 1, 1, 1, 1, 1, 1, 0]e o valor do primeiro rótulo deve ser 0.
A train_modelfunção deve aceitar uma lista de evidências e uma lista de rótulos, e retornar um scikit-learnclassificador de vizinho mais próximo (um classificador k-vizinhos mais próximos onde k = 1) ajustado a esses dados de treinamento.

Observe que já importamos para você from sklearn.neighbors import KNeighborsClassifier. Você precisará usar um KNeighborsClassifiernesta função.
A evaluatefunção deve aceitar uma lista de rótulos labels(os rótulos reais dos usuários no conjunto de teste) e uma lista de rótulos predictions(os rótulos previstos pelo seu classificador) e retornar dois valores de ponto flutuante (sensitivity, specificity).

sensitivitydeve ser um valor de ponto flutuante de 0 a 1 representando a “taxa de verdadeiros positivos”: a proporção de rótulos positivos reais que foram identificados com precisão.
specificitydeve ser um valor de ponto flutuante de 0 a 1 representando a “taxa de verdadeiros negativos”: a proporção de rótulos negativos reais que foram identificados corretamente.
Você pode presumir que cada etiqueta se referirá 1a resultados positivos (usuários que concluíram a compra) ou 0a resultados negativos (usuários que não concluíram a compra).
Você pode assumir que a lista de rótulos verdadeiros conterá pelo menos um rótulo positivo e pelo menos um rótulo negativo.
Você não deve modificar nada shopping.pyalém das funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar `python3` numpyou pandas`python4` ou qualquer coisa de `python3` scikit-learn, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros. Você não deve modificar `python3` shopping.csv.

Dicas
Para obter informações e exemplos sobre como carregar dados de um arquivo CSV, consulte a documentação do CSV do Python .
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/shopping
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 shopping.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/shopping
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/shopping.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)

projeto2 = Nim
A versão mais recente do Python que você deve usar neste curso é a Python 3.12.

Crie uma IA que aprenda a jogar Nim por meio de aprendizado por reforço.

$ python play.py
Playing training game 1
Playing training game 2
Playing training game 3
...
Playing training game 9999
Playing training game 10000
Done training

Piles:
Pile 0: 1
Pile 1: 3
Pile 2: 5
Pile 3: 7

AI's Turn
AI chose to take 1 from pile 2.
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
Lembre-se que no jogo Nim, começamos com um certo número de pilhas, cada uma com um certo número de objetos. Os jogadores jogam em turnos: na sua vez, o jogador remove qualquer número não negativo de objetos de qualquer pilha que não esteja vazia. Quem remover o último objeto perde.

Você pode imaginar uma estratégia simples para este jogo: se houver apenas uma pilha com três objetos restantes e for sua vez, a melhor opção é remover dois desses objetos, deixando o terceiro e último objeto para o seu oponente remover. Mas se houver mais pilhas, a estratégia se torna consideravelmente mais complexa. Neste problema, construiremos uma IA para aprender a estratégia deste jogo por meio de aprendizado por reforço. Ao jogar repetidamente contra si mesma e aprender com a experiência, nossa IA eventualmente aprenderá quais ações tomar e quais evitar.

Em particular, usaremos o aprendizado por reforço Q-learning neste projeto. Lembre-se de que, no aprendizado por reforço Q-learning, tentamos aprender um valor de recompensa (um número) para cada (state, action)par. Uma ação que resulta na perda do jogo terá uma recompensa de -1, uma ação que resulta na perda do outro jogador terá uma recompensa de 1 e uma ação que resulta na continuação do jogo terá uma recompensa imediata de 0, mas também terá alguma recompensa futura.

Como representaremos os estados e as ações dentro de um programa em Python? Um "estado" no jogo Nim é simplesmente o tamanho atual de todas as pilhas. Um estado, por exemplo, pode ser [1, 1, 3, 5], representando o estado com 1 objeto na pilha 0, 1 objeto na pilha 1, 3 objetos na pilha 2 e 5 objetos na pilha 3. Uma "ação" no jogo Nim será um par de inteiros (i, j), representando a ação de retirar jobjetos da pilha i. Assim, a ação (3, 5)representa a ação "da pilha 3, retire 5 objetos". Aplicar essa ação ao estado [1, 1, 3, 5]resultaria no novo estado [1, 1, 3, 0](o mesmo estado, mas com a pilha 3 agora vazia).

Lembre-se de que a fórmula principal do Q-learning está abaixo. Sempre que estamos em um determinado estado se realizamos uma ação a, podemos atualizar o valor Q Q(s, a)de acordo com:

Q(s, a) <- Q(s, a) + alpha * (new value estimate - old value estimate)
Na fórmula acima, alphaé a taxa de aprendizado (o quanto valorizamos novas informações em comparação com as informações que já possuímos). new value estimaterepresenta a soma da recompensa recebida pela ação atual e a estimativa de todas as recompensas futuras que o jogador receberá. é old value estimatesimplesmente o valor existente para Q(s, a). Ao aplicar essa fórmula sempre que nossa IA realiza uma nova ação, com o tempo ela começará a aprender quais ações são melhores em qualquer situação.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/4/nim.zip e descompacte-o.
Entendimento
Primeiro, abra o arquivo nim.py. Há duas classes definidas neste arquivo ( Nime NimAI) juntamente com duas funções ( traine play). Nim, train, e playjá foram implementadas para você, enquanto NimAIdeixa algumas funções para você implementar.

Observe a Nimclasse, que define como um jogo em Nim é jogado. Na __init__função, note que todo jogo em Nim precisa manter o controle de uma lista de pilhas, um jogador atual (0 ou 1) e o vencedor do jogo (se houver). A available_actionsfunção retorna um conjunto de todas as ações disponíveis em um estado. Por exemplo, Nim.available_actions([2, 1, 0, 0])retorna o conjunto {(0, 1), (1, 1), (0, 2)}, já que as três ações possíveis são pegar 1 ou 2 objetos da pilha 0, ou pegar 1 objeto da pilha 1.

As funções restantes são usadas para definir a jogabilidade: a other_playerfunção determina quem é o oponente de um determinado jogador, switch_playermuda o jogador atual para o jogador oponente e moveexecuta uma ação no estado atual, trocando o jogador atual para o jogador oponente.

Em seguida, observe a NimAIclasse, que define nossa IA que aprenderá a jogar Nim. Note que, na __init__função, começamos com um self.qdicionário vazio. O self.qdicionário manterá o controle de todos os valores Q atuais aprendidos por nossa IA, mapeando (state, action)pares para um valor numérico. Como detalhe de implementação, embora geralmente representemos stateo estado como uma lista, como listas não podem ser usadas como chaves de dicionário em Python, usaremos uma versão em tupla do estado ao obter ou definir valores em ` self.q.

Por exemplo, se quiséssemos definir o valor Q do estado [0, 0, 0, 2]e da ação (3, 2)para -1, escreveríamos algo como

self.q[(0, 0, 0, 2), (3, 2)] = -1
Observe também que cada NimAIobjeto possui um valor ` alphaa` e um epsilonvalor `b` que serão usados ​​para o aprendizado por reforço Q e para a seleção de ações, respectivamente.

A updatefunção já está escrita para você e recebe como entrada um estado old_state, uma ação tomada nesse estado action, o estado resultante após a execução dessa ação new_statee uma recompensa imediata por realizar essa ação reward. A função então realiza o aprendizado por reforço (Q-learning) obtendo primeiro o valor Q atual para o estado e a ação (chamando `get_state_and_action` get_q_value), determinando as melhores recompensas futuras possíveis (chamando `get_best_future_rewards` best_future_reward) e, em seguida, usando ambos os valores para atualizar o valor Q (chamando `get_best_future_rewards` update_q_value). A implementação dessas três funções fica a seu critério.

Por fim, a última função que resta não ser implementada é a choose_actionfunção que seleciona uma ação a ser tomada em um determinado estado (seja de forma gulosa ou usando o algoritmo epsilon-greedy).

As classes `Application` Nime `Application` NimAIsão usadas nas funções `train` traine `train` . A função `train` treina uma IA executando jogos simulados contra ela mesma, retornando a IA totalmente treinada. A função `train` aceita uma IA treinada como entrada e permite que um jogador humano jogue uma partida de Nim contra a IA.playtrainnplay

Especificação
Complete a implementação de get_q_value, update_q_value, best_future_reward, e choose_actionem nim.py. Para cada uma dessas funções, sempre que uma função aceitar um statecomo entrada, você pode assumir que se trata de uma lista de inteiros. Sempre que uma função aceitar um actioncomo entrada, você pode assumir que se trata de um par (i, j)de inteiros representando uma pilha ie um número de objetos j.

A get_q_valuefunção deve aceitar como entrada um estado statee actionuma ação e retornar o valor Q correspondente para esse par estado/ação.

Lembre-se de que os valores Q são armazenados no dicionário self.q. As chaves self.qdevem estar na forma de (state, action)pares, onde stateé uma tupla com todos os tamanhos de pilhas em ordem, e actioné uma tupla (i, j)representando uma pilha e um número.
Se não existir nenhum valor Q para o par estado/ação em self.q, então a função deve retornar 0.
A update_q_valuefunção recebe um estado state, uma ação action, um valor Q existente old_q, uma recompensa atual rewarde uma estimativa de recompensas futuras future_rewards, e atualiza o valor Q para o par estado/ação de acordo com a fórmula de aprendizado por reforço Q.

Lembre-se de que a fórmula do Q-learning é:Q(s, a) <- old value estimate + alpha * (new value estimate - old value estimate)
Lembre-se que essa alphaé a taxa de aprendizagem associada ao NimAIobjeto.
A estimativa de valor antiga é simplesmente o valor Q existente para o par estado/ação. A nova estimativa de valor deve ser a soma da recompensa atual e da recompensa futura estimada.
A best_future_rewardfunção aceita um statevalor como entrada e retorna a melhor recompensa possível para qualquer ação disponível naquele estado, de acordo com os dados em self.q.

Para qualquer ação que ainda não exista self.qpara o estado em questão, deve-se assumir que ela possui um valor Q de 0.
Se não houver ações disponíveis no estado, você deve retornar 0.
A choose_actionfunção deve aceitar um statevalor como entrada (e, opcionalmente, um epsilonindicador para definir se o algoritmo epsilon-greedy deve ser usado) e retornar uma ação disponível nesse estado.

Se epsilonfor False, sua função deve se comportar de forma gulosa e retornar a melhor ação possível disponível naquele estado (ou seja, a ação que possui o maior valor Q, usando 0 se nenhum valor Q for conhecido).
Se epsilonfor True, sua função deve se comportar de acordo com o algoritmo epsilon-greedy, escolhendo uma ação aleatória disponível com probabilidade self.epsilone, caso contrário, escolhendo a melhor ação disponível.
Se várias ações tiverem o mesmo valor Q, qualquer uma dessas opções será um valor de retorno aceitável.
Você não deve modificar nada nim.pyalém das funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar `python3` numpyou pandas`python4`, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros. Você pode modificar `python3` play.pypara testar por conta própria.

Dicas
Se lst`is` for uma lista, então `is` tuple(lst)pode ser usado para convertê-la lstem uma tupla.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/nim
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 nim.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/nim
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/nim.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua arquivos ou pastas além daqueles que você foi instruído a modificar na especificação acima. (Ou seja, não envie seu diretório inteiro!)
