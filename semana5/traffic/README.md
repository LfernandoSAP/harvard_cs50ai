# Traffic — Processo de Experimentação

Para a função `get_model`, testei três arquiteturas diferentes de rede neural convolucional, treinando cada uma por 10 épocas no dataset GTSRB completo (43 categorias) e medindo a acurácia no conjunto de teste.

## Experimento 1 — Baseline

Duas camadas convolucionais (32 e 64 filtros, kernel 3x3) cada uma seguida de max pooling 2x2, depois uma camada densa de 128 unidades com dropout de 0.5 antes da camada de saída.

Resultado: acurácia de treino 85.91%, acurácia de teste **94.81%**, loss de teste 0.198. A acurácia de teste ficou até acima da de treino, sinal de que o dropout estava regularizando bem o modelo sem prejudicar o aprendizado.

## Experimento 2 — Sem dropout

Removi a camada de `Dropout` da arquitetura do experimento 1, mantendo o resto igual.

Resultado: o modelo **não conseguiu aprender** — a acurácia ficou estagnada em torno de 5.8% durante praticamente todo o treino (loss parado em ~3.49), e a acurácia de teste caiu para 5.28%. Para 43 categorias, o chute aleatório dá ~2.3%, então o modelo aprendeu muito pouco antes de travar. Isso foi uma surpresa: eu esperava apenas overfitting (treino alto, teste baixo) ao remover o dropout, não uma estagnação completa do treinamento. Provavelmente o modelo ficou preso em um mínimo local ruim logo nas primeiras épocas, e o dropout do experimento 1 ajudava a evitar justamente esse tipo de travamento, além de regularizar.

## Experimento 3 — Arquitetura mais profunda

Três camadas convolucionais (32, 64 e 128 filtros) cada uma com max pooling, seguidas de uma camada densa de 256 unidades com dropout de 0.5.

Resultado: acurácia de treino 89.31%, acurácia de teste **97.45%**, loss de teste 0.1054. Foi o melhor resultado dos três — a camada extra de convolução e o aumento na largura da camada densa permitiram extrair características mais ricas das imagens sem causar overfitting, já que o dropout continuou presente.

## Conclusão

A arquitetura final usada em `get_model` é a do Experimento 3 (3 blocos convolucionais + dense 256 + dropout 0.5), por ter obtido a melhor acurácia de teste (97.45%) entre as testadas. A principal lição foi a importância do dropout: sem ele, o treino simplesmente não convergiu, mesmo em uma arquitetura mais simples que já havia funcionado bem antes.
