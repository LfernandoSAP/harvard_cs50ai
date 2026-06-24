projeto = Tráfego

A versão mais recente do Python que você deve usar neste curso é a Python 3.12. Isso é particularmente importante para este projeto, devido às interações com o TensorFlow .

Crie uma IA para identificar qual sinal de trânsito aparece em uma fotografia.

$ python traffic.py gtsrb
Epoch 1/10
500/500 [==============================] - 5s 9ms/step - loss: 3.7139 - accuracy: 0.1545
Epoch 2/10
500/500 [==============================] - 6s 11ms/step - loss: 2.0086 - accuracy: 0.4082
Epoch 3/10
500/500 [==============================] - 6s 12ms/step - loss: 1.3055 - accuracy: 0.5917
Epoch 4/10
500/500 [==============================] - 5s 11ms/step - loss: 0.9181 - accuracy: 0.7171
Epoch 5/10
500/500 [==============================] - 7s 13ms/step - loss: 0.6560 - accuracy: 0.7974
Epoch 6/10
500/500 [==============================] - 9s 18ms/step - loss: 0.5078 - accuracy: 0.8470
Epoch 7/10
500/500 [==============================] - 9s 18ms/step - loss: 0.4216 - accuracy: 0.8754
Epoch 8/10
500/500 [==============================] - 10s 20ms/step - loss: 0.3526 - accuracy: 0.8946
Epoch 9/10
500/500 [==============================] - 10s 21ms/step - loss: 0.3016 - accuracy: 0.9086
Epoch 10/10
500/500 [==============================] - 10s 20ms/step - loss: 0.2497 - accuracy: 0.9256
333/333 - 5s - loss: 0.1616 - accuracy: 0.9535
Quando fazer isso
Até quinta-feira, 31 de dezembro de 2026, às 20h59 GMT-3

Como obter ajuda
Faça perguntas ao Ed !
Faça perguntas em qualquer uma das comunidades do CS50 !
Fundo
À medida que a pesquisa avança no desenvolvimento de carros autônomos, um dos principais desafios é a visão computacional , que permite a esses veículos compreender o ambiente ao seu redor a partir de imagens digitais. Em particular, isso envolve a capacidade de reconhecer e distinguir placas de sinalização – placas de pare, placas de limite de velocidade, placas de dê a preferência e outras.

Neste projeto, você usará o TensorFlow para construir uma rede neural capaz de classificar placas de trânsito com base em imagens dessas placas. Para isso, você precisará de um conjunto de dados rotulado: uma coleção de imagens que já foram categorizadas de acordo com a placa de trânsito representada nelas.

Existem vários conjuntos de dados desse tipo, mas para este projeto, usaremos o conjunto de dados German Traffic Sign Recognition Benchmark (GTSRB), que contém milhares de imagens de 43 tipos diferentes de placas de trânsito.

Começando
Baixe o código de distribuição em https://cdn.cs50.net/ai/2023/x/projects/5/traffic.zip e descompacte-o.
Baixe o conjunto de dados para este projeto e descompacte-o. Mova o gtsrbdiretório resultante para dentro do seu trafficdiretório.
Dentro do trafficdiretório, execute o comando pip3 install -r requirements.txtpara instalar as dependências deste projeto: opencv-pythonpara processamento de imagens, scikit-learnpara funções relacionadas a aprendizado de máquina e tensorflowpara redes neurais.
Entendimento
Primeiro, examine o conjunto de dados abrindo o gtsrbdiretório. Você notará 43 subdiretórios neste conjunto de dados, numerados 0de 1 a 4. 42Cada subdiretório numerado representa uma categoria diferente (um tipo diferente de placa de trânsito). Dentro de cada diretório de placa de trânsito, há uma coleção de imagens desse tipo de placa.

Em seguida, observe a função `train.model` traffic.py. Nela main, aceitamos como argumentos de linha de comando um diretório contendo os dados e (opcionalmente) um nome de arquivo para salvar o modelo treinado. Os dados e os rótulos correspondentes são então carregados do diretório de dados (através da load_datafunção `train.model`) e divididos em conjuntos de treinamento e teste. Depois disso, a get_modelfunção `train.model` é chamada para obter uma rede neural compilada que é então ajustada aos dados de treinamento. O modelo é então avaliado nos dados de teste. Finalmente, se um nome de arquivo do modelo foi fornecido, o modelo treinado é salvo em disco.

As funções load_data`and` e ` get_modelor` ficam a seu critério para implementação.

Especificação
Conclua a implementação de load_datae get_modelem traffic.py.

A load_datafunção deve aceitar como argumento data_diro caminho para um diretório onde os dados estão armazenados e retornar arrays de imagens e seus respectivos rótulos para cada imagem no conjunto de dados.
Você pode assumir que data_dirhaverá um diretório com o nome de cada categoria, numerado 0de 0 a 10. NUM_CATEGORIES - 1Dentro de cada diretório de categoria haverá um certo número de arquivos de imagem.
Use o módulo OpenCV-Python ( cv2) para ler cada imagem como um numpy.ndarray(um numpyarray multidimensional). Para passar essas imagens para uma rede neural, as imagens precisarão ter o mesmo tamanho, portanto, certifique-se de redimensionar cada imagem para ter largura IMG_WIDTHe altura IMG_HEIGHT.
A função deve retornar uma tupla (images, labels). images`images` deve ser uma lista de todas as imagens no conjunto de dados, onde cada imagem é representada como um vetor numpy.ndarraydo tamanho apropriado. `category` labelsdeve ser uma lista de inteiros, representando o número da categoria para cada uma das imagens correspondentes na imageslista.
Sua função deve ser independente de plataforma: ou seja, deve funcionar independentemente do sistema operacional. Observe que no macOS, o /caractere `\` é usado para separar componentes de caminho, enquanto \no Windows, o caractere `\` é usado. Use `\ os.sep` e os.path.join`\` conforme necessário, em vez de usar o caractere separador específico da sua plataforma.
A get_modelfunção deve retornar um modelo de rede neural compilado.
Você pode assumir que a entrada para a rede neural terá o formato (IMG_WIDTH, IMG_HEIGHT, 3)(isto é, uma matriz representando uma imagem de largura IMG_WIDTH, altura IMG_HEIGHTe 3valores para cada pixel para vermelho, verde e azul).
A camada de saída da rede neural deve ter NUM_CATEGORIESunidades, uma para cada categoria de sinal de trânsito.
O número de camadas e os tipos de camadas que você inclui entre elas ficam a seu critério. Você pode experimentar com:
diferentes números de camadas convolucionais e de pooling
diferentes números e tamanhos de filtros para camadas convolucionais
diferentes tamanhos de piscina para camadas de pooling
diferentes números e tamanhos de camadas ocultas
cair fora
Em um arquivo separado chamado README.md , documente (em pelo menos um ou dois parágrafos) seu processo de experimentação. O que você tentou? O que funcionou bem? O que não funcionou bem? O que você observou?
Em última análise, grande parte deste projeto consiste em explorar a documentação, investigar diferentes opções cv2e tensorflowver que resultados se obtêm ao experimentá-las!

Você não deve modificar nada traffic.pyalém das funções que a especificação exige que você implemente, embora possa escrever funções adicionais e/ou importar outros módulos da biblioteca padrão do Python. Você também pode importar numpy`python3` ou `python4` pandas, se estiver familiarizado com eles, mas não deve usar nenhum outro módulo Python de terceiros. Você pode modificar as variáveis ​​globais definidas no início do arquivo para testar seu programa com outros valores.

Dicas
Confira a visão geral oficial do TensorFlow Keras para obter algumas diretrizes sobre a sintaxe de construção de camadas de redes neurais. O código-fonte da aula também pode ser útil.
A documentação do OpenCV-Python pode ser útil para ler imagens como matrizes e, em seguida, redimensioná-las.
Depois de redimensionar uma imagem img, você pode verificar suas dimensões imprimindo o valor de img.shape. Se você redimensionou a imagem corretamente, seu formato deverá ser (30, 30, 3)(assumindo que IMG_WIDTHe IMG_HEIGHTsejam ambos 30).
Se você quiser praticar com um conjunto de dados menor, pode baixar um conjunto de dados modificado que contém apenas 3 tipos diferentes de placas de trânsito em vez de 43.
Testando
Se desejar, você pode executar o comando abaixo (após configurarcheck50 o sistema) para avaliar a correção do seu código. Isso não é obrigatório; você pode simplesmente enviar o código seguindo os passos ao final desta especificação, e esses mesmos testes serão executados em nosso servidor. De qualquer forma, certifique-se de compilar e testar o código você mesmo também!

check50 ai50/projects/2024/x/traffic
Execute o comando abaixo para avaliar o estilo do seu código usando style50.

style50 traffic.py
Lembre-se de que você não pode importar nenhum módulo (além daqueles da biblioteca padrão do Python) que não esteja explicitamente autorizado neste documento . Fazer isso não só impedirá check50a execução do programa, como também impedirá submit50a avaliação da sua tarefa, já que o programa utiliza o check50módulo `python3`. Se isso acontecer, você provavelmente importou algo não permitido ou modificou o código de distribuição de forma não autorizada, de acordo com a especificação. Certamente existem ferramentas que facilitam alguns desses projetos, mas esse não é o objetivo aqui; você está aprendendo conceitos mais complexos. Se não dissermos aqui que você pode usá-las, você não pode.

Como enviar
Acesse este link , faça login com sua conta do GitHub e clique em "Autorizar cs50" . Em seguida, marque a caixa indicando que deseja conceder à equipe do curso acesso às suas submissões e clique em " Participar do curso" .
Instale o Git e, opcionalmente, instale osubmit50 .
Se você instalou o programa submit50, execute
submit50 ai50/projects/2024/x/traffic
Caso contrário, usando o Git, envie seu trabalho para https://github.com/me50/USERNAME.git, onde USERNAMEé seu nome de usuário do GitHub, em um branch chamado ai50/projects/2024/x/traffic.

Se você enviar seu código diretamente usando o Git, em vez de submit50, não inclua o gtsrbdiretório como parte do seu envio. (Ele é muito grande e o avaliador automático quase certamente atingirá o tempo limite ao tentar processá-lo.) submit50irá excluí-lo automaticamente para você.

O trabalho deve ser avaliado em até cinco minutos. Depois, você pode acessar https://cs50.me/cs50ai para ver seu progresso!