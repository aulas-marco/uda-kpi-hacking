# Métricas e indicadores

*KPI Hacking, aula 1. Material de leitura e consulta.*

O número de mortes no trânsito de um país depende de uma regra escolhida antes da contagem. A base internacional IRTAD registra as mortes ocorridas até 30 dias depois do acidente. Quando Gray et al. (2015, cap. 4) estudaram o assunto, o Vietnã contava apenas quem morria nas primeiras 24 horas e a Moldávia contava até um ano depois. Um mesmo conjunto de acidentes teria um total de mortes diferente em cada um desses registros.

Os números que chegam a um gestor passaram por decisões desse tipo, porque alguém definiu o que entra na contagem, em que momento registrar e como fazer a conta. O relatório mostra o resultado final e raramente informa essas escolhas. Esta aula ensina a examiná-las, que é o sentido da palavra *hacking* no nome da disciplina.

Ao final da leitura, você deve conseguir:

- Diferenciar uma métrica de um indicador.
- Explicar o que um indicador representa e o que ele deixa de fora.
- Comparar as formas de expressar um número.
- Avaliar se um indicador é válido e confiável.

O texto pode ser lido separadamente das outras aulas. Os casos sem fonte citada são fictícios e foram criados para o curso com números que facilitam a conta.

## A regra de contagem muda o resultado

Considere uma região fictícia em que 100 pessoas sofreram acidentes graves de trânsito em um ano. Nas primeiras 24 horas morreram 60 delas, entre o segundo e o trigésimo dia morreram outras 24 e até completar um ano morreram mais 6. A tabela mostra o que seria publicado com cada regra de contagem para essas 100 pessoas.

| Regra de contagem | Mortes registradas | Feridos graves registrados |
| --- | --- | --- |
| Até 24 horas | 60 | 40 |
| Até 30 dias | 60 + 24 = 84 | 16 |
| Até um ano | 60 + 24 + 6 = 90 | 10 |

O número de mortes da última linha é 50% maior que o da primeira. Quem comparasse essa região com outra que usa uma regra distinta poderia concluir que uma delas tem motoristas piores ou hospitais melhores. A conclusão estaria errada, porque a comparação teria medido a diferença entre as regras.

![Diagrama com uma barra de 100 pessoas acidentadas e três barras alinhadas. Elas mostram 60 mortes com a regra de 24 horas, 84 com a de 30 dias e 90 com a de um ano.](../assets/images/a01-regra-de-contagem.svg)

*Figura 1 — As mesmas 100 pessoas contadas por três regras. Fonte: elaboração própria com números fictícios.*

O mesmo acontece dentro de uma empresa. O número de clientes ativos depende de quanto tempo sem comprar transforma um cliente em inativo. O de projetos atrasados depende de a data de referência ser a original ou a última renegociada. Duas filiais podem discutir por meses qual delas atende melhor até descobrir que uma conta o prazo a partir do pedido e a outra a partir da aprovação do crédito.

## Definição de métrica e de indicador

Os termos desta aula têm as definições a seguir.

**Métrica** é uma quantidade obtida por uma regra de cálculo definida. O número de pedidos entregues no mês é uma métrica quando está escrito o que conta como pedido e o que conta como entregue.

**Indicador** é uma métrica escolhida para representar um aspecto do desempenho e lida em relação a uma referência para responder a uma pergunta. Uma distribuidora fictícia de livros didáticos entregou 2.000 pedidos no mês. Esse número se torna um indicador do abastecimento das lojas quando o gerente o compara com a previsão de 2.200 pedidos para saber se elas terão livros na volta às aulas.

A diferença entre os dois está no uso, porque a mesma métrica pode ser indicador para várias pessoas ou para nenhuma. O número de pedidos informa o financeiro sobre a receita esperada e informa o estoque sobre a carga de trabalho. Uma lista extensa de métricas só apoia uma decisão depois que alguém define que aspecto do trabalho cada uma representa e com que valor será comparada.

| Elemento | Métrica | Indicador |
| --- | --- | --- |
| Exige regra de cálculo | Sim | Sim |
| Representa um aspecto do desempenho | Ainda sem essa função | Sim, e a escolha precisa ser justificada |
| Precisa de uma referência | Dispensa | Sim, como uma meta, um histórico ou um limite |
| Responde a uma pergunta | Dispensa | Sim, e a pergunta deve ser declarada |
| Exemplo da distribuidora | 2.000 pedidos entregues no mês | 2.000 pedidos entregues contra a previsão de 2.200, para saber se as lojas terão livros na volta às aulas |

## Definição operacional

Entre a ideia do que se quer medir e o número existe um trabalho de definição. Uma definição operacional está completa quando duas pessoas com acesso aos mesmos dados chegam ao mesmo valor sem conversar entre si. A tabela mostra o que ela precisa registrar e traz a definição dos pedidos entregues no mês pela distribuidora fictícia da seção anterior.

| Item | O que registrar | Definição dos pedidos entregues no mês |
| --- | --- | --- |
| **O que conta** | O evento e a unidade | O pedido recebido pela loja, contado uma única vez mesmo que chegue em duas viagens |
| **O que fica fora** | As exclusões | O pedido cancelado, o pedido devolvido por inteiro e o envio de amostras |
| **O momento do registro** | O ponto do processo em que o evento é contado | A assinatura da loja no comprovante de entrega |
| **A fórmula** | A conta, com numerador e denominador quando o resultado é uma razão | A soma dos comprovantes assinados do primeiro ao último dia do mês |
| **A fonte** | O sistema ou a pessoa que registra | O comprovante assinado pela loja e digitado pela equipe de entrega |

O sistema da distribuidora listava 2.145 pedidos marcados para o mês e nenhum estava a caminho no último dia. A definição retira 145 deles:

- 60 foram cancelados pela loja antes da saída do caminhão.
- 45 foram devolvidos por inteiro no recebimento.
- 40 eram envios de amostras.

O resultado é 2.145 − 145 = 2.000 pedidos entregues. Uma pessoa que contasse as saídas do caminhão usaria os mesmos dados e chegaria a 2.145 − 60 = 2.085. A diferença de 85 pedidos vem apenas da definição e a escolha entre as duas contagens depende da pergunta. As saídas representam melhor o trabalho dos caminhões e os pedidos entregues representam melhor o abastecimento das lojas.

A fonte também precisa estar escrita, porque um sistema automático e uma pessoa interessada no resultado erram de modos diferentes. Nesse exemplo, a equipe de entrega digita o comprovante e a assinatura da loja permite conferir o que a equipe registrou.

### A definição operacional em uma universidade

Poister et al. (2015, cap. 5) mostram o mesmo trabalho com a relação entre alunos e professores de uma universidade. Para calculá-la, alguém precisa decidir se contam os alunos de tempo parcial e os alunos a distância. A mesma decisão é necessária para os professores afastados e para os que ocupam cargos administrativos.

Uma universidade fictícia tem 12.000 alunos, dos quais 3.000 são de tempo parcial. Dos seus 800 professores, 200 estão afastados ou em cargos administrativos. Se todos entram na conta, a relação é de 12.000 ÷ 800 = 15 alunos por professor. Se o aluno de tempo parcial conta como meio aluno e só entram os professores que estão dando aula, a relação passa a ser de 10.500 ÷ 600 = 17,5. A segunda definição se aproxima mais do que um aluno encontra na sala. Quem lê apenas o número 15 em um folheto da universidade não tem como saber qual definição foi usada.

### O uso dos termos em outros autores

As definições de métrica e de indicador são uma síntese do curso e você encontrará outras. Bourne e Bourne (2011, cap. 2) usam medida e indicador de desempenho como sinônimos. Croll e Yoskovitz (2013) chamam quase tudo de métrica. O guia de indicadores do Plano Plurianual brasileiro define o indicador como um instrumento que identifica, mede e descreve aspectos de uma realidade (Ministério do Planejamento, Desenvolvimento e Gestão, 2018, p. 12).

O gestor pode adotar qualquer um desses vocabulários desde que preserve a distinção entre contar alguma coisa e usar a contagem para representar um desempenho. Para a contagem, basta que a conta esteja certa. O uso como indicador exige também uma justificativa de que aquela conta representa o desempenho em questão.

## Características verdadeiras e medidas substitutas

Mesmo com a definição operacional completa, um indicador representa apenas uma parte do que se quer conhecer. A gestão da qualidade explica esse limite. O engenheiro japonês Kaoru Ishikawa separava as características verdadeiras da qualidade das características substitutas (como citado em Austin, 1996, cap. 2). No exemplo da bobina de papel usada por um jornal, o comprador quer um papel que não rasgue durante a impressão. O único teste direto dessa qualidade é imprimir, o que consome o papel. Por isso ele mede o peso e a espessura, que são fáceis de obter e têm uma relação imperfeita com a resistência do papel.

O gestor que avalia uma organização está na posição desse comprador. A satisfação de um cliente, a capacidade de inovação de uma área e a qualidade de uma aula não podem ser observadas diretamente. Registram-se no lugar delas as respostas a um questionário, o número de produtos lançados e as notas de prova. Cada um desses registros deixa de fora uma parte do que se gostaria de conhecer.

Gray et al. (2015, cap. 2) descrevem o risco de essa limitação ser esquecida com o tempo. Uma universidade que acompanha a qualidade da pesquisa pelo número de artigos publicados pode, depois de alguns anos, tratar a publicação como se fosse a própria qualidade. Os autores chamam essas medidas aproximadas de *proxies*. Quase toda gestão depende de algum *proxy* e precisa registrar o que ele deixa de fora.

### Os sentidos da palavra desempenho

Parte da confusão vem da própria palavra desempenho, que tem mais de um sentido. Segundo Gray et al. (2015, cap. 2), ela pode indicar o resultado obtido, o modo como o trabalho foi feito ou a forma como esse trabalho é percebido por quem o avalia. Um time de futebol pode vencer com um jogo ruim que desagrada à torcida, caso em que o resultado é bom e os outros dois sentidos são ruins.

Em um hospital, a taxa de recuperação dos pacientes descreve o resultado, o cumprimento dos protocolos descreve o processo e a avaliação feita pelas famílias descreve a percepção. Um diretor que pede "um indicador de desempenho do hospital" ainda não disse o que quer saber. Antes de qualquer medida, ele precisa definir qual desses sentidos importa para a decisão que vai tomar.

## A forma do número

O mesmo fato pode ser expresso de várias maneiras e cada uma mostra uma parte dele. A tabela resume as formas mais comuns com base na discussão de Poister et al. (2015, cap. 5) e acrescenta exemplos de gestão.

| Forma | Exemplo | O que mostra | O que pode esconder |
| --- | --- | --- | --- |
| Número absoluto | 47 clientes sem entrega | A escala do problema | O tamanho da base |
| Média | 3,2 dias para responder | O nível geral | Os casos extremos |
| Mediana | Metade respondida em até 2 dias | O caso típico | A gravidade dos piores casos |
| Percentual | 91% respondidos em até 3 dias | A parcela dentro do padrão | Quanto esperou quem ficou fora |
| Taxa por exposição | 20 acidentes por milhão de horas | O risco em unidades de tamanhos diferentes | O número pequeno de casos |
| Índice composto | Nota 3,6 de satisfação interna | Várias dimensões em um só valor | Qual dimensão piorou |

### Efeito da escolha entre média e mediana

Poister et al. (2015, cap. 5) usam a qualidade das estradas para mostrar que a escolha da estatística altera a decisão. O exemplo a seguir desenvolve a ideia deles com números fictícios que permitem refazer a conta. Um gerente regional cuida de dez trechos, cada um com uma nota de irregularidade em que o valor mais alto indica a pista pior:

2, 2, 3, 3, 4, 4, 5, 5, 14, 18

A soma das notas é 60 e a média dos dez trechos é 6,0. Os dois valores centrais são 4 e 4, o que resulta em uma mediana de 4,0. Com o orçamento do ano, o gerente precisa escolher entre reformar os dois piores trechos e reparar quatro trechos medianos.

No primeiro plano, ele reforma os dois trechos péssimos e ambos passam a ter nota 4. A soma cai para 36 e a média para 3,6. Os dois valores centrais continuam sendo 4 e 4, de modo que a mediana fica em 4,0.

No segundo plano, ele faz pequenos reparos nos quatro trechos de nota 4 e 5, que passam a ter nota 3. A soma cai para 54 e a média para 5,4. Os valores centrais agora são 3 e 3, o que leva a mediana para 3,0.

| Plano | Média antes | Média depois | Mediana antes | Mediana depois |
| --- | --- | --- | --- | --- |
| Reformar os dois piores | 6,0 | 3,6 | 4,0 | 4,0 |
| Reparar quatro trechos medianos | 6,0 | 5,4 | 4,0 | 3,0 |

Uma diretoria que cobra a mediana elogiará o gerente por deixar os dois trechos perigosos como estão, porque só o reparo dos trechos medianos melhora esse indicador. A cobrança pela média dá a ele um motivo para começar pelos dois piores. Nesse exemplo, a estatística escolhida pela diretoria define em quais trechos o orçamento do ano será gasto.

![Três gráficos de barras com a média e a mediana das notas de dez trechos de estrada. O primeiro mostra a situação antes da obra. Os outros mostram a reforma dos dois piores e o reparo de quatro trechos medianos.](../assets/images/a01-media-e-mediana.svg)

*Figura 2 — A escolha da estatística altera o plano escolhido. Fonte: elaboração própria a partir da ideia de Poister et al. (2015, cap. 5).*

### Razões e taxas

Croll e Yoskovitz (2013, cap. 2) defendem que uma boa métrica seja comparativa, compreensível, expressa como razão ou taxa e capaz de mudar o comportamento de quem a lê. O argumento em favor das razões é que elas já trazem uma comparação. Os autores criticam as métricas de vaidade, como o total acumulado de cadastros. Esse total só cresce e deixa o leitor satisfeito sem indicar o que fazer.

Suponha um serviço com 10.000 cadastros, dos quais 4.000 usaram o produto no último mês. Um ano depois são 12.000 cadastros e 3.600 usuários ativos, de modo que o total de cadastros subiu 20%. O percentual de ativos cai de 4.000 ÷ 10.000 = 40% para 3.600 ÷ 12.000 = 30%. Quem apresenta apenas o gráfico de cadastros deixa de informar a perda de 400 usuários ativos.

A taxa também corrige comparações entre unidades de tamanhos diferentes. A filial A teve 4 acidentes em 100 mil horas trabalhadas e a filial B teve 6 em 300 mil. Pelo número absoluto, B é a mais perigosa. Por milhão de horas trabalhadas, A tem 40 acidentes e B tem 20. O risco de quem trabalha em A é o dobro, embora com poucos eventos essa diferença ainda precise ser confirmada em um período maior.

### Número absoluto

A preferência por razões tem limite, porque uma operadora que informa 99,9% de sucesso em um milhão de chamadas deixou de completar 1.000 delas. O responsável por um serviço de emergência precisa conhecer essas 1.000 chamadas, que o percentual não mostra. A posição adotada neste curso é que a forma depende da decisão. As razões e taxas permitem comparar unidades e períodos e o número absoluto permite dimensionar o dano e o esforço necessário para corrigi-lo. A média precisa vir com a distribuição sempre que os casos extremos forem o problema.

## Validade e confiabilidade

A confiabilidade e a validade permitem avaliar se um indicador merece ser usado. Os dois conceitos vêm da pesquisa científica e aparecem em Poister et al. (2015, cap. 5) aplicados à gestão.

A **confiabilidade** trata do erro aleatório. Um indicador confiável produz resultados parecidos quando a mesma situação é medida de novo ou por outra pessoa. Se dois supervisores classificam as mesmas 100 reclamações e discordam em 30 delas, a gravidade média das reclamações varia conforme quem estava de plantão.

A **validade** trata do desvio sistemático e um indicador é válido quando representa aquilo que afirma representar. As ocorrências registradas pela polícia medem apenas os crimes comunicados, porque muitas vítimas não procuram a delegacia. O número fica sempre abaixo do total de crimes cometidos. Ele também pode subir quando a população passa a confiar mais na polícia e registra crimes que antes não comunicava.

O tiro ao alvo é uma comparação conhecida para mostrar os dois conceitos juntos (Trochim, s.d.). O centro do alvo é aquilo que se quer conhecer e cada tiro é uma medida da mesma situação. A distância entre os tiros mostra a confiabilidade e a posição da média deles em relação ao centro mostra a validade.

As duas propriedades formam quatro combinações:

- **Confiável e válido:** os tiros ficam juntos no centro.
- **Confiável e inválido:** os tiros ficam juntos e longe do centro, porque todos erram para o mesmo lado.
- **Pouco confiável e válido na média:** os tiros se espalham em volta do centro. Cada um erra para um lado e a média deles cai no centro.
- **Pouco confiável e inválido:** os tiros se espalham longe do centro e a média também erra.

![Quatro alvos com cinco tiros cada um. No primeiro os tiros estão juntos no centro. No segundo estão juntos e longe do centro. No terceiro estão espalhados e a média cai no centro. No quarto estão espalhados e a média fica longe do centro.](../assets/images/a01-tiro-ao-alvo.svg)

*Figura 3 — As quatro combinações de confiabilidade e validade no tiro ao alvo. Fonte: elaboração própria a partir da comparação descrita por Trochim (s.d.).*

A terceira combinação divide os autores. Trochim (s.d.) considera que ela produz uma estimativa válida para o grupo e avisa que cada medida isolada continua inconsistente. Brown (s.d.) trata a confiabilidade como condição necessária para a validade e considera essa combinação impossível. Este curso usa a expressão "válido na média" para lembrar esse limite. Um indicador assim pode representar bem o conjunto de um ano e enganar quem decide com o valor de um único mês.

A tabela mostra como cada combinação aparece em um painel e que teste ajuda a reconhecê-la.

| Situação | Sinal no painel | Teste possível |
| --- | --- | --- |
| Confiável e válido | O valor é estável e muda quando o trabalho muda | Verificar se ele acompanhou uma mudança conhecida |
| Confiável e inválido | O valor é estável e discorda do que se vê no campo | Procurar uma segunda fonte, de preferência com o cliente do processo |
| Pouco confiável e válido na média | O valor oscila sem que nada tenha mudado no trabalho e a média de vários meses concorda com o campo | Pedir a duas pessoas que meçam os mesmos casos e comparar os resultados |
| Pouco confiável e inválido | O valor oscila sem que nada tenha mudado no trabalho e a média também discorda do campo | Comparar os resultados de duas pessoas e depois comparar a média com uma segunda fonte |

A segunda combinação é a mais difícil de perceber em um painel. O erro aleatório aparece como oscilação e chama atenção. O erro sistemático se repete todo mês com o mesmo sinal, de modo que a regularidade do número leva o leitor a confiar nele.

### Exemplo das balanças

Quatro balanças que pesam cinco vezes o mesmo objeto mostram as combinações com números. A confiável e válida repete o peso certo. A confiável e inválida marca sempre dois quilos a mais. A pouco confiável e válida na média marca valores acima e abaixo do peso certo, que se compensam na média. A pouco confiável e inválida oscila em torno de um valor dois quilos acima do certo.

Para a primeira balança, o teste é acrescentar um peso conhecido e conferir se o resultado aumenta na mesma quantidade. Para a segunda, o teste é pesar o objeto em outra balança. A terceira revela o problema quando a pesagem é repetida e os resultados não coincidem. A quarta exige repetir a pesagem e comparar a média com a de outra balança.

![Quatro balanças com cinco pesagens do mesmo objeto. Na primeira os valores estão juntos sobre o peso verdadeiro. Na segunda estão juntos em dois quilos a mais. Na terceira estão espalhados e a média acerta. Na quarta estão espalhados e a média fica dois quilos acima.](../assets/images/a01-confiabilidade-e-validade.svg)

*Figura 4 — Confiabilidade e validade em quatro balanças. Fonte: elaboração própria com números fictícios.*

## Um exemplo completo na central de atendimento

A resolução no primeiro contato é um dos indicadores mais usados em centrais de atendimento. Ela procura responder se o problema do cliente foi resolvido sem que ele precisasse ligar de novo. Marr (2012, cap. 55) apresenta uma central que recebeu 200 mil ligações em um mês para tratar 150 mil solicitações e a mede de três maneiras.

A primeira usa a estatística das chamadas. Como cada solicitação precisa de ao menos uma ligação, as 50 mil ligações excedentes são tratadas como repetição e o indicador é 150.000 ÷ 200.000 = 75%. O dado sai pronto do sistema e por isso é o mais barato dos três.

A segunda usa o registro dos atendentes, que marcam ao final da ligação se o problema foi resolvido, com resultado de 78%. A terceira usa uma pesquisa com os clientes depois da ligação, que chega a 72%.

| Fonte | Resultado | Pergunta que de fato responde | Principal limite |
| --- | --- | --- | --- |
| Estatística de chamadas | 75% | Quantas ligações foram necessárias por solicitação? | Supõe que toda ligação excedente repete a anterior |
| Registro do atendente | 78% | O atendente considera o caso resolvido? | Quem registra tem interesse no resultado |
| Pesquisa com o cliente | 72% | O cliente acredita que o caso foi resolvido? | O cliente pode descobrir depois que não foi |

A pesquisa com o cliente tem um limite de prazo, porque uma cobrança indevida só está corrigida quando a fatura seguinte chega com o valor certo. Marr recomenda perguntar de novo depois desse prazo. Ele informa que 67% dos clientes em média acreditam que o problema foi resolvido e que em 20% desses casos a solução não se confirma. A conta que segue dessas duas informações é 67% × (1 − 0,20) = 53,6%. A solução confirmada fica mais de 13 pontos abaixo do que o cliente declara no dia da ligação.

![Diagrama em duas faixas, em que a primeira mostra a mesma central medida em 75%, 78% e 72% conforme a fonte. A segunda mostra a queda de 67% para 53,6% quando a solução é conferida depois da fatura.](../assets/images/a01-resolucao-no-primeiro-contato.svg)

*Figura 5 — A resolução no primeiro contato vista por três fontes e confirmada depois da fatura. Fonte: elaboração própria com dados de Marr (2012, cap. 55).*

Suponha que o gerente dessa central tenha verba para um único projeto. O registro dos atendentes mostra 78% e o levaria a investir no treinamento de uma equipe que já trabalha bem. A pesquisa feita depois da fatura mostra que os atendentes prometem uma correção que o setor de cobrança não executa. Com essa informação, a verba iria para o setor de cobrança, que é onde o erro acontece.

Uma solução razoável combina duas fontes com funções declaradas. A estatística de chamadas é barata e estável, o que permite acompanhar a tendência todos os dias. A pesquisa feita com uma amostra depois do prazo de confirmação mostra o nível real de resolução a cada mês. Se as duas começarem a se afastar, a gerência sabe que algo mudou no modo de registrar ou no modo de resolver.

## Aplicação ao seu trabalho

Escolha um indicador que você recebe ou produz todo mês. O ideal é um número que já tenha sido usado em alguma reunião para justificar uma decisão. Responda às perguntas abaixo por escrito, porque a dificuldade de responder costuma indicar algo que ninguém definiu.

| Pergunta | O que registrar |
| --- | --- |
| Que aspecto do desempenho ele representa? | Uma frase com o que você gostaria de conhecer, sem mencionar o número |
| Que pergunta ele responde? | A pergunta e a pessoa que a faz |
| O que conta e o que fica fora? | O evento, a unidade e as exclusões |
| Em que momento o dado é registrado e por quem? | O ponto do processo, o sistema ou a pessoa |
| Qual é a fórmula? | Numerador, denominador e período |
| Com o que ele é comparado? | Histórico, limite, meta ou outra unidade |
| O que ele esconde? | Ao menos um caso real que o número não mostrou |

O exemplo a seguir mostra o nível de detalhe esperado. Uma analista de recursos humanos acompanha o percentual de treinamentos concluídos para saber se as pessoas conseguem operar o novo sistema de compras. A pergunta vem da diretora de suprimentos, que quer saber se pode desligar o sistema antigo. Conta como concluído o curso em que o funcionário abriu todas as telas. Ficam fora os terceirizados, que fazem um terço das compras. O dado vem da plataforma de ensino no momento em que a última tela é aberta. O percentual não mostra se a pessoa leu o conteúdo nem se consegue operar o sistema.

A analista pode manter o percentual para cobrar as inscrições e acrescentar outra medida, como a parcela de pedidos de compra feitos no sistema novo sem ajuda do suporte. Essa segunda medida está mais próxima do que a diretora precisa saber antes de desligar o sistema antigo.

## Exercícios

**1.** Uma loja virtual informa em seu painel "15.400 pedidos no mês". Explique por que esse número é uma métrica e escreva uma versão dele que seja um indicador com pergunta e referência.

**2.** Uma equipe de suporte recebeu 200 chamados, dos quais 180 foram resolvidos em 1 dia e 20 foram resolvidos em 31 dias. Calcule a média, a mediana e o percentual resolvido em até 3 dias. Diga qual das três formas você apresentaria a um diretor preocupado com cancelamentos de contrato e justifique a escolha.

**3.** Uma empresa mede a inovação pelo valor investido em pesquisa e desenvolvimento, com um dado da contabilidade que é auditado e quase não tem erro. Avalie a confiabilidade e a validade desse indicador como medida de inovação da empresa.

**4.** Duas filiais disputam o prêmio de segurança. A primeira teve 3 acidentes em 60 mil horas trabalhadas e a segunda teve 9 acidentes em 450 mil horas. Compare as duas pelo número absoluto e pela taxa por milhão de horas trabalhadas e indique que cuidado você tomaria antes de entregar o prêmio a uma das filiais.

**5.** Uma fábrica pediu aos funcionários, em uma campanha, que relatassem quase acidentes. Os relatos passaram de 12 para 48 por mês e o gerente quer cancelar a campanha porque "a segurança piorou". Escreva o que você diria a ele e que outro dado pediria para avaliar a segurança.

### Respostas comentadas

**1.** O número tem uma regra de cálculo implícita. Ele ainda não representa um aspecto do desempenho nem está sendo comparado. Uma versão possível é "15.400 pedidos no mês, 77% da capacidade de 20.000 do centro de distribuição, para decidir se é preciso contratar temporários em novembro". Outras respostas são corretas quando trazem a pergunta e a referência. Falta ainda verificar a definição, a começar pela inclusão ou exclusão dos pedidos cancelados na conta.

**2.** A soma dos tempos é 180 × 1 + 20 × 31 = 800 dias e a média é 800 ÷ 200 = 4 dias. A mediana é 1 dia, porque os valores centrais estão no grupo rápido. O percentual em até 3 dias é 180 ÷ 200 = 90%. Nenhuma das três medidas mostra sozinha que 20 clientes esperaram um mês. A média de 4 dias não corresponde a nenhum caso real. O diretor preocupado com cancelamentos precisa do percentual acompanhado do número absoluto e do tempo de quem ficou fora do padrão, como em "90% em até 3 dias e 20 clientes esperando 31 dias".

**3.** A confiabilidade é alta, porque duas pessoas com os mesmos registros chegam ao mesmo valor. A validade é baixa. O investimento é um insumo e representa o esforço de inovar. Uma empresa pode gastar muito em projetos que nunca chegam ao mercado e outra pode inovar bastante com pouco dinheiro. Gray et al. (2015, cap. 4) usam esse mesmo caso para mostrar uma medida que falha no teste de medir o que pretende. A auditoria do dado não corrige o problema, porque confere apenas a conta e deixa sem exame a interpretação dela.

**4.** Pelo número absoluto, a primeira filial parece melhor, com 3 acidentes contra 9. Pela taxa, ela tem 3 ÷ 0,06 = 50 acidentes por milhão de horas e a segunda tem 9 ÷ 0,45 = 20. O risco individual é maior na primeira. Antes do prêmio, convém verificar se as duas registram os mesmos tipos de acidente e se o período é longo o suficiente para que um único evento não mude a ordem. Convém verificar também se o próprio prêmio não estimula os supervisores ou os funcionários a esconder ocorrências.

**5.** O indicador mede relatos e o aumento era o efeito esperado da campanha. O número de relatos representa a disposição das pessoas para avisar e só indiretamente o perigo existente na fábrica. Para saber se a segurança piorou, o gerente precisa olhar os acidentes com afastamento no mesmo período ou uma inspeção independente das áreas. O cancelamento da campanha faria o número cair e eliminaria a informação que permite agir antes do acidente.

## Resumo para consulta

- Todo número de gestão resulta de escolhas sobre o que contar, o que excluir, quando registrar e como calcular.
- A métrica é uma quantidade com regra de cálculo definida. O indicador é uma métrica usada para representar um aspecto do desempenho, com referência e pergunta.
- Quase todo indicador é um substituto do que se quer conhecer. Ele é aceitável enquanto se sabe o que deixa de fora.
- A forma do número depende da decisão. A média, a mediana, a taxa e o número absoluto respondem a perguntas diferentes.
- Um indicador confiável pode ser inválido e um indicador pouco confiável pode acertar apenas na média. O teste mais útil é procurar uma segunda fonte, de preferência com quem recebe o resultado do trabalho.

O quadro-síntese reúne os conceitos da aula e usa como exemplo os pedidos entregues pela distribuidora, que foram definidos na seção “Definição operacional”.

![Quadro-síntese em três painéis, em que o primeiro define os pedidos entregues no mês por uma distribuidora fictícia. O segundo mostra como os 2.000 pedidos se tornam um indicador. O terceiro define validade e confiabilidade.](../assets/images/quadro-sintese-metricas-e-indicadores.svg)

*Figura 6 — Quadro-síntese da aula de métricas e indicadores. Fonte: elaboração própria.*

A aula seguinte trata dos KPIs. Ela parte de um indicador já bem definido e examina para que pessoa e para que decisão ele é importante a ponto de merecer atenção especial.

## Para saber mais

- **Gray et al. (2015), capítulos 2 e 4.** O capítulo 2 discute os sentidos de desempenho e o que acontece quando a medida aproximada passa a ser tratada como o próprio desempenho. O capítulo 4 traz as mortes no trânsito e muitos outros casos de definição.
- **Poister et al. (2015), capítulo 5.** É a leitura mais completa sobre formas do número, confiabilidade e validade. Os exemplos são do setor público e se adaptam bem a empresas.
- **Croll e Yoskovitz (2013), capítulo 2.** O texto é direto e foi escrito para *startups*. Leia a defesa das razões com a ressalva feita nesta aula.
- **Marr (2012), capítulo 55.** A ficha da resolução no primeiro contato mostra as fórmulas e os custos de cada forma de medir.

Os livros estão em inglês. A leitura deles é complementar e o conteúdo necessário para a disciplina está neste texto.

## Referências

Austin, R. D. (1996). *Measuring and managing performance in organizations*. Dorset House.

Bourne, M., & Bourne, P. (2011). *Handbook of corporate performance management*. Wiley.

Brown, J. (s.d.). Measurement. In *Industrial/organizational psychology*. Texas Wesleyan University. https://txwes.pressbooks.pub/iopsychologytxwes/chapter/2-4-measurement/

Croll, A., & Yoskovitz, B. (2013). *Lean analytics: Use data to build a better startup faster*. O'Reilly Media.

Gray, D., Micheli, P., & Pavlov, A. (2015). *Measurement madness: Recognizing and avoiding the pitfalls of performance measurement*. Wiley.

Marr, B. (2012). *Key performance indicators (KPI)*. Pearson.

Ministério do Planejamento, Desenvolvimento e Gestão. (2018). *Guia metodológico para indicadores PPA 2016-2019: Orientações básicas aplicadas à metodologia do Plano Plurianual* (3ª ed.). https://www.gov.br/economia/pt-br/assuntos/planejamento-e-orcamento/plano-plurianual-ppa/arquivos/ppas-anteriores/ppa-2016-2019/guia_indicadores_ppa.pdf

Poister, T. H., Aristigueta, M. P., & Hall, J. L. (2015). *Managing and measuring performance in public and nonprofit organizations: An integrated approach* (2nd ed.). Jossey-Bass.

Trochim, W. M. K. (s.d.). Reliability & validity. In *The research methods knowledge base*. Conjointly. https://conjointly.com/kb/reliability-and-validity/
