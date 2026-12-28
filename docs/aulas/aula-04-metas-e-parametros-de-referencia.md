# Metas e parâmetros de referência

*KPI Hacking, aula 4. Material de leitura e consulta.*

Uma empresa entrega 65% dos pedidos no prazo. Quem precisa dizer se o resultado é bom não consegue responder sem outra informação. No exemplo de Niven (2014, cap. 6), o padrão do setor é 80% e os principais concorrentes estão pouco abaixo disso. A comparação mostra à empresa o atraso em que está e permite discutir uma meta, que no exemplo do autor é de 85% para o ano seguinte.

O valor de 65% descreve a situação atual, o de 80% descreve a situação de outros e o de 85% expressa uma escolha. Muitas metas ruins resultam da confusão entre eles. Um caso comum é o da média do setor adotada como meta sem que ninguém pergunte se ela é possível ou suficiente.

Ao final da leitura, você deve conseguir:

- Diferenciar linha de base, parâmetro de referência e meta.
- Calcular se um resultado mudou de fato.
- Definir uma meta com três valores.
- Escolher um parâmetro comparável.
- Reconhecer as regras de cálculo que estimulam as pessoas a contornar a meta.

O texto pode ser lido separadamente das outras aulas. Os casos sem fonte citada são fictícios e foram criados para o curso.

## Linha de base, parâmetro de referência e meta

| Termo | O que é | Pergunta | No exemplo das entregas |
| --- | --- | --- | --- |
| **Linha de base** | O desempenho atual do processo medido por tempo suficiente para mostrar a sua variação | Onde estamos? | 65% no prazo |
| **Parâmetro de referência** | Um valor externo ou histórico usado para comparar | Com o que faz sentido comparar? | 80% no setor |
| **Meta** | O nível que se decide alcançar em um prazo | Onde queremos chegar e até quando? | 85% no próximo ano |

A linha de base e o parâmetro descrevem fatos e podem ser conferidos. A meta é uma decisão e por isso precisa de um responsável e de uma justificativa. O parâmetro de referência é conhecido também pelo termo em inglês *benchmark*. Ele pode vir de uma exigência do cliente ou de uma norma. Pode vir também da média de um setor, do melhor concorrente ou do histórico da própria organização.

### Variação comum da linha de base

Todo processo varia. Um hospital não atende exatamente o mesmo número de pessoas todos os dias e uma transportadora não entrega sempre a mesma proporção de pedidos no prazo. Quem ignora essa variação comemora altas e cobra explicações de baixas que nada significam.

O exemplo a seguir trata de outra empresa. Os doze últimos meses de uma transportadora fictícia tiveram os seguintes percentuais de entregas no prazo:

84, 86, 85, 83, 87, 85, 86, 84, 85, 86, 83, 86

A média é 1.020 ÷ 12 = 85%. O quarto mês teve 83% e o quinto teve 87%, o que parece uma piora seguida de uma recuperação. O gráfico de controle é uma técnica da gestão da qualidade que permite testar essa impressão. A versão mais simples dele, para valores individuais, começa pela diferença entre cada mês e o seguinte sem o sinal:

2, 1, 2, 4, 2, 1, 2, 1, 1, 3, 3

A média dessas onze diferenças é 22 ÷ 11 = 2. Os limites da variação comum ficam a 2,66 vezes esse valor acima e abaixo da média de 85%. O número 2,66 é uma constante estatística que o método usa para valores individuais.

- **Limite superior:** 85 + 2,66 × 2 = 90,3%.
- **Limite inferior:** 85 − 2,66 × 2 = 79,7%.

Os doze meses estão dentro dos limites. A diferença entre 83% e 87% faz parte do funcionamento normal do processo e a reunião para explicar o quarto mês teria produzido uma história sem fundamento. A linha de base da transportadora é uma faixa de aproximadamente 80% a 90%, centrada em 85%.

O cálculo também informa o que esperar de uma meta. Uma meta mensal de 87% será atingida algumas vezes por acaso sem melhoria alguma. Uma meta de 95% está fora do alcance do processo como ele é hoje e só será cumprida se algo mudar no trabalho ou no modo de contar. Bourne e Bourne (2011, cap. 6) recomendam estudar o desempenho ao longo do tempo com esse tipo de técnica antes de fixar qualquer valor.

![Gráfico de controle com doze meses entre 83% e 87% e média de 85%. Os limites são 79,7% e 90,3%. A meta de 87% fica dentro da faixa e a de 95% fica acima dela.](../assets/images/a04-variacao-comum.svg)

*Figura 1 — Faixa de variação comum da transportadora e metas de 87% e 95%. Fonte: elaboração própria com números fictícios.*

## Pesquisas sobre metas

A prática de fixar metas é defendida por pesquisadores da motivação e criticada por autores da gestão da qualidade.

Edwin Locke e Gary Latham estudaram o efeito de metas específicas e difíceis sobre o desempenho em tarefas. Segundo Gray et al. (2015, cap. 6), 90% dos estudos desses pesquisadores e de seus colegas encontraram efeitos positivos ou parcialmente positivos. O resultado vale sob condições. A pessoa precisa estar livre de metas que se contradigam, comprometida com a meta e com capacidade e recursos para alcançá-la.

Para a gestão da qualidade, metas numéricas geram pressão, baixam a confiança e levam à manipulação de dados e a um desempenho pior no fim (Bourne & Bourne, 2011, cap. 6). O argumento central é que a maior parte do resultado depende do processo e que a pessoa que trabalha nele tem pouco poder para alterá-lo sozinha.

As posições ficam menos distantes quando se observa o que cada uma estuda. A pesquisa sobre motivação examina o esforço de quem persegue a meta e a gestão da qualidade examina a capacidade do processo. Se um entregador já faz a rota da melhor forma possível, uma meta mais alta só pode ser atingida com outra rota, outro veículo ou outra definição de atraso. A meta ajuda quando existe esforço ou atenção a mobilizar. Quando o limite está no processo, ela precisa vir com um plano que diga o que será feito de modo diferente.

## Mínimo, estimativa e desafio

Bourne e Bourne (2011, cap. 6) descrevem uma situação comum. A direção combina com a equipe de vendas uma meta ambiciosa para estimular o esforço. A produção recebe o mesmo valor, entende que é uma previsão e prepara capacidade para ele. Finanças também recebe o valor, entende que é o mínimo garantido e monta o caixa sobre ele. Cada área supôs um uso porque a meta foi comunicada sem dizer se era um estímulo, uma previsão ou um piso.

O custo da confusão pode ser calculado. Uma empresa fictícia define a meta de vender 10.000 unidades a R$ 100. A equipe comercial sabe que o provável é vender 8.500, o que de fato acontece. Finanças havia comprometido R$ 1 milhão de receita e recebe R$ 850 mil, com falta de R$ 150 mil. A produção fabricou 1.500 unidades a mais ao custo de R$ 60 cada uma e tem R$ 90 mil parados em estoque. A equipe de vendas fez um bom trabalho e a empresa terminou o período com um problema de caixa por falta de R$ 150 mil de receita.

Este curso recomenda registrar os três valores separadamente e com nomes próprios.

| Valor | Significado | Quem usa | No exemplo |
| --- | --- | --- | --- |
| **Mínimo** | O nível abaixo do qual é preciso agir imediatamente | Finanças para assumir compromissos | 7.800 unidades |
| **Estimativa** | O resultado mais provável com o que está planejado | Produção para dimensionar a capacidade | 8.500 unidades |
| **Desafio** | O nível que exige trabalhar de outra forma | Vendas para buscar novas soluções | 10.000 unidades |

O registro dos três valores antecipa uma conversa difícil para a hora de planejar. Se finanças precisa de 9.000 unidades para fechar o ano e a estimativa é de 8.500, a diferença aparece quando ainda é possível cortar uma despesa ou mudar o plano comercial.

![Diagrama em duas faixas. Na primeira, três áreas leem de formas diferentes a meta de 10.000 unidades. O resultado são R$ 90 mil parados em estoque e uma falta de R$ 150 mil. A segunda traz uma régua com o mínimo, a estimativa e o desafio e indica quem usa cada valor.](../assets/images/a04-minimo-estimativa-desafio.svg)

*Figura 2 — Leituras da meta única e valores que a substituem. Fonte: elaboração própria com números fictícios sobre a situação descrita por Bourne e Bourne (2011, cap. 6).*

### Grau de ambição da meta

Os autores divergem sobre o quanto uma meta deve ser difícil. Bourne e Bourne (2011) querem que ela seja realista diante da capacidade do processo e do que ocorre no mercado. Andy Grove dirigiu a Intel e defendia objetivos altos a ponto de a chance de alcançá-los ser de 50% mesmo com muito esforço (como citado em Niven & Lamorte, 2016, cap. 1). Niven e Lamorte (2016, cap. 3) seguem essa linha para os OKRs, método que combina objetivos e resultados-chave. Em uma escala de 0 a 1, eles consideram adequada uma média de realização entre 0,6 e 0,7. Um resultado sempre próximo de 1 indica metas fáceis demais.

A diferença depende do uso que se faz do resultado. Grove também insistia que os objetivos não eram um documento legal e não deveriam ser a única base para avaliar uma pessoa. Uma equipe pode aceitar uma meta com metade da chance de fracasso quando o fracasso serve para aprender. Se a mesma meta definir o bônus, a pessoa racional negocia um valor baixo no início do ano ou procura um jeito de fazer o número aparecer no fim.

O curso recomenda escolher a ambição junto com a consequência. Metas de desafio ficam para a exploração de soluções novas com liberdade para errar e metas que afetam remuneração ficam perto da capacidade demonstrada e dentro do que a pessoa controla.

### Metas de desempenho e de aprendizagem

Quando a tarefa é nova, uma meta de resultado pode atrapalhar. Gray et al. (2015, cap. 6) diferenciam as metas de desempenho das metas de aprendizagem. As primeiras pedem um nível de resultado e as segundas pedem a descoberta de um modo de chegar lá. Uma equipe que nunca vendeu pela internet trabalha melhor com a tarefa de testar quatro formas de anúncio e comparar os custos do que com a ordem de vender R$ 200 mil no primeiro mês. A meta de resultado entra depois, quando os testes já produziram uma linha de base para o custo de cada venda.

## Escolha do parâmetro de referência

Um parâmetro externo parece mais objetivo do que uma opinião interna, embora também possa levar a erros. Gray et al. (2015, cap. 5) reúnem casos que ajudam a formular as perguntas certas antes de comparar.

**Definição da medida.** O Reino Unido parecia ter muito mais mortes por doenças do coração do que a França. Parte da diferença estava no preenchimento dos registros, porque na dúvida os médicos britânicos anotavam insuficiência cardíaca e os franceses tinham uma categoria para causa desconhecida. Um gerente que compara a sua rotatividade com a média de uma associação do setor precisa saber se a média inclui estagiários, temporários e aposentadorias.

**Estratégia da organização comparada.** A Zara apareceria mal em uma comparação de uso de armazéns, porque os mantém meio vazios de propósito. A folga permite responder rápido às mudanças da moda, que é a estratégia dela. Um concorrente que imitasse o indicador de ocupação dos melhores do setor perderia a rapidez para ganhar uma eficiência que não faz parte do seu plano.

**Unidade de comparação.** Por quilômetro percorrido, andar a pé ou de bicicleta parece muito mais perigoso do que andar de carro. Por hora de viagem a diferença diminui bastante, já que o carro percorre mais quilômetros no mesmo tempo. A base do cálculo precisa corresponder à pergunta, que pode ser sobre a distância a vencer ou sobre o tempo de exposição.

**Efeito do acaso no *ranking*.** Em uma equipe de vendas com mercados iguais, parte dos melhores de um trimestre cai no seguinte e parte dos piores sobe sem que ninguém tenha mudado o modo de trabalhar. Esse efeito se chama regressão à média. Ele aparece, por exemplo, com dez pessoas que lançam dois dados cuja soma tem média 7. Quem tirou 11 na primeira rodada provavelmente vai tirar menos na segunda. Quem tirou 3 provavelmente vai tirar mais. Um chefe que elogia os primeiros e repreende os últimos verá o elogiado piorar e o repreendido melhorar. A conclusão dele será que a repreensão funciona melhor do que o elogio, embora os dois resultados venham do acaso.

### Fontes de parâmetros

Niven (2014, cap. 6) lista fontes úteis e um cuidado para cada uma. A tabela adapta a lista e acrescenta o cliente.

| Fonte | Quando ajuda | Cuidado |
| --- | --- | --- |
| Histórico próprio | Quando a definição ficou estável no período | Um histórico ruim torna qualquer melhora aparente |
| Média do setor | Para saber se o resultado está fora do comum | Verificar se o cálculo é o mesmo |
| Melhor organização | Para descobrir o que é possível | Copiar uma prática sem o conjunto que a sustenta traz pouco efeito |
| Quem executa o trabalho | Para conhecer a capacidade real e os obstáculos | Perguntar antes de associar a resposta a recompensas |
| Cliente ou norma | Quando existe um nível mínimo exigido | Cumprir o mínimo pode ser insuficiente para competir |

## Efeitos da meta de quatro horas na emergência inglesa

O sistema de saúde inglês oferece um dos casos mais estudados. Os pacientes esperavam demais na emergência e o governo determinou que fossem atendidos e liberados ou internados em até quatro horas. A exigência intermediária era de 90% dos pacientes, com a intenção de chegar a 100% em março de 2003. Em 2005 ela foi revista para 98% (Gray et al., 2015, cap. 6).

O efeito positivo foi documentado. Kelman e Friedman, de Harvard, encontraram reduções expressivas no tempo de espera entre 2003 e 2006 e nenhuma evidência dos efeitos nocivos que tinham como hipótese. Propper e colegas compararam a Inglaterra com a Escócia, que não adotou o mesmo regime. A redução na parcela de pessoas à espera de tratamento eletivo foi maior na Inglaterra (como citados em Gray et al., 2015, cap. 6).

Os desvios também foram documentados. Alguns hospitais criaram unidades de decisão clínica para onde levavam quem estava perto de completar as quatro horas. Ao entrar na unidade, o paciente deixava de contar como em espera, embora continuasse aguardando. Em certos lugares a unidade era separada da emergência por uma linha pintada no chão. Bevan e Hood relatam ainda hospitais que mantinham pacientes em filas de ambulâncias do lado de fora até ter certeza de que conseguiriam atendê-los dentro do prazo (como citado em Poister et al., 2015, cap. 5).

O caso mais grave foi o do hospital de Mid Staffordshire, que se esforçava para cumprir as metas do governo. A fiscalização encontrou ali uma mortalidade na emergência de 27% a 45% acima da média, o que equivalia a algo entre 400 e 1.200 mortes além do esperado (Gray et al., 2015, cap. 6). Entre as falhas encontradas estava a avaliação inicial da gravidade dos pacientes, que era feita por funcionários da recepção. Essa falha indica que a meta de tempo não explica sozinha o resultado. O exemplo mostra que um hospital pode cumprir a meta e cuidar mal do paciente sem que o painel avise.

O conjunto dessas evidências impede uma conclusão simples a favor ou contra as metas. Ele ensina a examinar uma meta de tempo pelos aspectos da tabela.

| Aspecto | Pergunta | No caso inglês |
| --- | --- | --- |
| Início e fim da contagem | O que faz o relógio começar e parar? | A entrada no hospital e a passagem para outra unidade |
| Comportamento perto do limite | O que acontece com o caso que está prestes a passar do prazo? | Transferência para a unidade de decisão clínica |
| Medida independente | Que outro dado mostraria o dano? | A evolução clínica de quem passou por essa unidade |

![Duas linhas do tempo. O tempo registrado termina pouco antes das quatro horas. A espera do paciente começa na ambulância e continua na unidade de decisão clínica.](../assets/images/a04-relogio-da-emergencia.svg)

*Figura 3 — Tempo registrado e tempo de espera na emergência inglesa. Fonte: elaboração própria a partir de Gray et al. (2015, cap. 6) e Poister et al. (2015, cap. 5).*

A distribuição dos tempos também deve ser examinada. Se muitos casos terminam em 3 horas e 55 minutos e quase nenhum em 4 horas e 5 minutos, a equipe está trabalhando em função do limite de tempo. O percentual de pacientes atendidos dentro do prazo esconde essa concentração perto do limite de quatro horas.

## Regras de cálculo que estimulam o desvio

A forma de calcular a meta pode incentivar o comportamento errado mesmo com pessoas honestas e um indicador válido.

### Corrida no fim do período

Quando o resultado é apurado em uma data, parte do trabalho se concentra perto dela. Na mesma emergência inglesa, Gray et al. (2015, cap. 6) relatam uma semana de medição anunciada com antecedência em que o cumprimento da meta subiu de 85% para 93%. Em uma pesquisa com médicos do setor, 56% dos hospitais apareciam com pessoal extra contratado para aqueles sete dias e 14% com cirurgias canceladas. O número era verdadeiro naquela semana e pouco dizia sobre as outras. O problema diminui quando a medição é contínua ou feita em datas que ninguém conhece antes.

### Efeito catraca

O efeito catraca aparece quando o bom resultado de um ano se transforma automaticamente no ponto de partida do ano seguinte. O nome vem da catraca que só gira para um lado. Gray et al. (2015, cap. 6) contam o caso do escritório de uma empresa internacional em Moscou, que recebia como meta as vendas do ano corrente mais 25%. A meta de 2010 era de um milhão de euros. Em setembro as vendas já passavam desse valor e o diretor começou a segurar pedidos até a virada do ano.

A conta a seguir usa valores fictícios para mostrar o raciocínio dele. Suponha que o escritório pudesse vender € 1,3 milhão.

| Escolha | Vendas registradas em 2010 | Meta de 2011 | Pedidos já garantidos para 2011 |
| --- | --- | --- | --- |
| Registrar tudo | € 1.300.000 | € 1.625.000 | 0 |
| Segurar parte dos pedidos | € 1.050.000 | € 1.312.500 | € 250.000 |

Nos dois casos o diretor cumpre a meta de 2010. Ao segurar os pedidos, ele começa 2011 com uma meta € 312.500 menor e € 250 mil já vendidos. A empresa perde receita no ano, deixa clientes esperando e recebe uma informação falsa sobre o mercado. A própria regra de somar 25% às vendas do ano tornava previsível o comportamento do diretor.

![Barras de vendas de 2010 e metas de 2011 em duas escolhas. Com o registro de tudo, a meta seguinte é de € 1.625.000. Com € 250.000 em pedidos segurados, ela é de € 1.312.500 e uma parte já está vendida.](../assets/images/a04-efeito-catraca.svg)

*Figura 4 — Vantagem do diretor ao segurar pedidos com a regra de 25%. Fonte: elaboração própria com valores fictícios sobre o caso de Gray et al. (2015, cap. 6).*

A correção é definir a meta a partir do mercado e da capacidade com uma regra combinada para mais de um ano.

### Efeito limiar

O efeito limiar aparece quando todos têm o mesmo valor a atingir e um prêmio fixo ao alcançá-lo. Em uma equipe fictícia, três vendedores recebem a meta de R$ 500 mil. O primeiro atende uma região forte e chega ao valor em agosto. O segundo tem condições de chegar lá em dezembro. A terceira atende uma região pequena e já sabe em março que ficará longe. A meta estimula apenas o segundo, porque o primeiro ganha pouco por continuar vendendo e a terceira desiste cedo.

A correção depende da causa. Metas ajustadas ao potencial de cada região resolvem a diferença entre os vendedores e um prêmio proporcional ao resultado evita o degrau, porque cada venda a mais conta.

## Roteiro para definir uma meta

O roteiro abaixo reúne as recomendações da aula e segue de perto a ordem proposta por Bourne e Bourne (2011, cap. 6), em que a meta aparece depois do estudo do processo e antes do plano de ação.

1. **Confirme o objetivo e o indicador.** Verifique se o indicador representa o objetivo antes de calcular qualquer valor.
2. **Estabeleça a linha de base.** Use dados de pelo menos alguns períodos e calcule a faixa de variação comum.
3. **Escolha o parâmetro de referência.** Verifique a definição, a estratégia e a unidade de comparação.
4. **Estude a capacidade.** Pergunte o que limita o resultado hoje e se a pessoa cobrada pode alterar esse limite.
5. **Registre mínimo, estimativa e desafio.** Diga quem vai usar cada valor.
6. **Defina a consequência.** Decida o que acontece se a meta for atingida, se faltar pouco ou se faltar muito.
7. **Teste a regra de cálculo.** Procure a corrida no fim do período, o efeito catraca e o efeito limiar.
8. **Escreva o plano de ação.** Diga o que será feito de modo diferente para que o resultado mude.

Bourne e Bourne avisam que esse roteiro exige tempo e sugerem que quem não puder fazer o trabalho direito talvez obtenha mais sem meta alguma. Nesse caso, continua sendo útil acompanhar o indicador e discutir a sua evolução.

## Aplicação ao seu trabalho

Escolha um indicador da sua área que tenha uma meta. Preencha a tabela e marque os campos que você não conseguiu responder, porque eles orientam a próxima conversa com quem definiu o valor da meta.

| Campo | O que registrar |
| --- | --- |
| Linha de base | Média e faixa dos últimos períodos, com a fonte |
| Parâmetro de referência | Valor, origem e diferença de definição |
| Meta atual | Valor, prazo e quem decidiu |
| Mínimo, estimativa e desafio | Os três valores e quem usa cada um |
| Consequência | O que muda para as pessoas conforme o resultado |
| Plano | O que é feito de modo diferente para chegar lá |
| Desvio mais provável | Como alguém atingiria a meta sem melhorar o trabalho |

Uma biblioteca universitária fictícia tinha a meta de 95% dos livros devolvidos no prazo. A linha de base era de 88%, com variação comum de 85% a 91%. O parâmetro vinha de outra biblioteca que emprestava por 30 dias, contra 14 dias nesta. O plano de ação estava em branco. O desvio mais provável já acontecia, porque os atendentes renovavam o empréstimo pelo sistema quando o aluno prometia devolver no dia seguinte. A equipe substituiu a meta única por um mínimo de 86%, uma estimativa de 90% e um desafio de 94%. O plano passou a incluir o envio de um aviso três dias antes do vencimento.

## Exercícios

**1.** Uma central de atendimento registrou satisfação de 70%, 74%, 71%, 73%, 72% e 72% nos últimos seis meses. Calcule a média, a média das diferenças entre meses seguidos e os limites da variação comum com a constante 2,66. No mês seguinte o resultado foi 69%. Diga se você convocaria uma reunião para explicar a queda e justifique a resposta com os limites calculados.

**2.** Um gerente define a meta de cada vendedor como o resultado do ano anterior mais 25%. Em setembro, um vendedor já passou da meta e começa a adiar pedidos para janeiro. Explique o comportamento dele e proponha uma mudança na regra de cálculo da meta.

**3.** Uma equipe assume o resultado-chave de conquistar 20 clientes novos no trimestre e termina com 12, depois de ter conquistado 5 no trimestre anterior. Diga se o resultado é bom e que informação falta para responder com segurança.

**4.** Um diretor lê que a média de absenteísmo do setor é de 4%. Ele fixa esse valor como meta para uma fábrica que está em 7% e inclui a cobrança no bônus dos supervisores. Aponte três problemas possíveis dessa meta e explique por que cada um deles pode ocorrer.

**5.** Um cartório promete atender em até 30 minutos. O painel mostra 96% de cumprimento e as reclamações aumentam a cada mês. Uma observação feita no local mostra que a senha só é entregue quando restam poucas pessoas na frente. Use os três aspectos do caso inglês para analisar a situação do cartório e a origem das reclamações.

**6.** Escreva mínimo, estimativa e desafio para o percentual de entregas no prazo da transportadora fictícia da seção “Variação comum da linha de base”. Suponha que ela vá trocar o sistema de rotas no segundo semestre. Justifique cada valor com base na faixa de variação comum que foi calculada para os doze meses anteriores.

### Respostas comentadas

**1.** A média é 432 ÷ 6 = 72%. As diferenças são 4, 3, 2, 1 e 0, com média de 10 ÷ 5 = 2. Os limites são 72 + 5,3 = 77,3% e 72 − 5,3 = 66,7%. O valor de 69% está dentro da faixa e sozinho não indica mudança. Uma reunião para explicar esse mês tende a produzir causas imaginárias. Deve ser investigada uma sequência de meses abaixo da média ou um valor fora dos limites. Seis meses são pouco para uma linha de base firme e os limites devem ser refeitos com mais dados.

**2.** A regra transforma o bom resultado de hoje em uma meta mais difícil amanhã, o que caracteriza o efeito catraca. O vendedor adia os pedidos para proteger o próximo ano. A regra pode partir do potencial da carteira de clientes, valer para um período maior ou limitar quanto do excedente entra na base seguinte. O aumento do percentual de 25% ou do valor do bônus fixo manteria o incentivo a adiar pedidos.

**3.** O número isolado permite mais de uma leitura. O resultado de 12 clientes é mais do que o dobro do trimestre anterior. Em relação aos 20, é 60%, valor que Niven e Lamorte considerariam razoável se os 20 fossem um desafio com metade da chance de sucesso. Falta saber se os 20 eram mínimo, estimativa ou desafio. Faltam também o desempenho em outros trimestres e o custo de cada cliente conquistado.

**4.** Os problemas possíveis incluem:

- A média do setor pode ter outra definição, por exemplo com ou sem licenças médicas.
- A fábrica pode ter condições de trabalho diferentes das do setor. Nesse caso, os 7% seriam sintoma de um problema que a meta não resolve.
- O supervisor controla apenas parte das causas. Com bônus em jogo, ele pode pressionar pessoas doentes a trabalhar ou deixar de registrar faltas.

Outra resposta aceitável aponta a falta de uma linha de base com a variação do indicador e a falta de um plano de ação.

**5.** A contagem começa na entrega da senha, de modo que o adiamento da entrega encurta o tempo registrado. Perto do limite, a equipe segura a senha e o atendimento continua no mesmo ritmo. A medida independente seria o tempo desde a entrada no prédio, obtido por amostra, ou uma pergunta ao cidadão na saída. O painel continuará próximo de 96% até que a definição do início da contagem mude.

**6.** Uma resposta possível usa 82% como mínimo, porque valores menores ficam perto do limite inferior de 79,7% e já pedem investigação. A estimativa pode ser de 87%, com o primeiro semestre em 85% e algum ganho no segundo. O desafio pode ser de 91%, que está acima da variação comum atual de até 90,3% e só será alcançado se o novo sistema mudar o processo. Outros valores são aceitáveis quando a justificativa considera a faixa atual e o que será feito de modo diferente.

## Resumo para consulta

- A linha de base descreve onde a organização está e o parâmetro de referência mostra com o que ela se compara. A meta expressa uma escolha.
- Uma variação dentro da faixa comum do processo dispensa explicação. Uma meta fora dessa faixa só é atingida com mudança no processo.
- Metas específicas funcionam quando há compromisso, capacidade, recursos e coerência com as outras metas.
- Mínimo, estimativa e desafio são três valores com usos distintos e devem ser registrados separadamente.
- Antes de adotar um parâmetro, verifique se a definição e a unidade de comparação são as mesmas e se a organização comparada tem uma estratégia parecida.
- A regra de cálculo pode estimular o desvio, como mostram a corrida no fim do período e os efeitos catraca e limiar.

O quadro-síntese traz a linha de base, o parâmetro e a meta da empresa que entrega 65% dos pedidos no prazo.

![Quadro-síntese em três painéis com a linha de base de 65%, o parâmetro de referência de 80% e a meta de 85%. Cada painel traz a pergunta correspondente e indica se o valor é um fato ou uma escolha.](../assets/images/quadro-sintese-metas-e-parametros.svg)

*Figura 5 — Quadro-síntese da aula de metas e parâmetros de referência. Fonte: elaboração própria com o exemplo de Niven (2014, cap. 6).*

A aula seguinte trata do alinhamento entre o KPI e o objetivo estratégico. Ela mostra o que fazer quando a meta está bem calculada e o indicador é o errado.

## Para saber mais

- **Gray et al. (2015), capítulo 6.** Apresenta as evidências a favor e contra o uso de metas, com as referências dos estudos sobre a emergência inglesa. As tabelas 6.1 e 6.2 resumem problemas e escolhas.
- **Gray et al. (2015), capítulo 5.** Trata de comparações externas e *rankings* com muitos exemplos.
- **Bourne e Bourne (2011), capítulo 6.** Apresenta os três usos da meta e o roteiro completo para defini-la.
- **Niven e Lamorte (2016), capítulo 3.** Explica a pontuação de resultados-chave e o que fazer quando ainda não há histórico.

Os livros estão em inglês. A leitura deles é complementar e o conteúdo necessário para a disciplina está neste texto.

## Referências

Bourne, M., & Bourne, P. (2011). *Handbook of corporate performance management*. Wiley.

Gray, D., Micheli, P., & Pavlov, A. (2015). *Measurement madness: Recognizing and avoiding the pitfalls of performance measurement*. Wiley.

Niven, P. R. (2014). *Balanced scorecard evolution: A dynamic approach to strategy execution*. Wiley.

Niven, P. R., & Lamorte, B. (2016). *Objectives and key results*. Wiley.

Poister, T. H., Aristigueta, M. P., & Hall, J. L. (2015). *Managing and measuring performance in public and nonprofit organizations: An integrated approach* (2nd ed.). Jossey-Bass.
