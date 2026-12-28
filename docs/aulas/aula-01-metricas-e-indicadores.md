# Métricas e indicadores

*KPI Hacking, aula 1. Material de leitura e consulta.*

Quantas pessoas morrem no trânsito de um país em um ano? A pergunta parece ter uma única resposta, obtida por contagem, embora dependa de uma decisão tomada antes de contar. A base internacional IRTAD registra como morte no trânsito a de quem morre até 30 dias depois do acidente. Quando Gray et al. (2015, cap. 4) estudaram o assunto, o Vietnã contava apenas quem morria nas primeiras 24 horas, enquanto a Moldávia contava até um ano depois. Com os mesmos acidentes e as mesmas vítimas, cada regra produz um número diferente.

Um gestor recebe todos os dias números que passaram por decisões desse tipo. Alguém escolheu o que contar, o que deixar de fora, em que momento registrar e como fazer a conta. O relatório mostra o resultado final e raramente informa as escolhas. Esta aula ensina a abrir o número para examinar essas escolhas, que é o sentido da palavra *hacking* no nome da disciplina.

Ao final da leitura, você deve conseguir diferenciar uma métrica de um indicador, explicar o que um indicador representa e o que ele deixa de fora, comparar as formas de expressar um número e avaliar se um indicador é válido e confiável. O texto pode ser lido separadamente das outras aulas, e os casos sem fonte citada são fictícios, criados para o curso com números escolhidos para facilitar a conta.

## A regra de contagem muda o resultado

Considere uma região fictícia em que 100 pessoas sofreram acidentes graves de trânsito em um ano. Nas primeiras 24 horas morreram 60 delas, entre o segundo e o trigésimo dia morreram outras 24 e até completar um ano morreram mais 6. A tabela mostra o que seria publicado com cada regra de contagem, para as mesmas 100 pessoas.

| Regra de contagem | Mortes registradas | Feridos graves registrados |
| --- | --- | --- |
| Até 24 horas | 60 | 40 |
| Até 30 dias | 60 + 24 = 84 | 16 |
| Até um ano | 60 + 24 + 6 = 90 | 10 |

A diferença entre a primeira e a última linha é de 50% no número de mortes, sem que nada tenha mudado nas estradas. Quem comparasse essa região com outra que usa uma regra distinta poderia concluir que uma delas tem motoristas piores ou hospitais melhores. A conclusão estaria errada, porque a comparação teria medido a diferença entre as regras.

O mesmo acontece dentro de uma empresa. O número de clientes ativos depende de quanto tempo sem comprar transforma um cliente em inativo. O número de projetos atrasados depende de a data de referência ser a original ou a última renegociada. Duas filiais podem discutir por meses qual delas atende melhor e descobrir que uma conta o prazo a partir do pedido e a outra a partir da aprovação do crédito.

## O que se quer conhecer e o que se consegue medir

A explicação mais útil para esse problema vem da gestão da qualidade. O engenheiro japonês Kaoru Ishikawa separava as características verdadeiras da qualidade das características substitutas (como citado em Austin, 1996, cap. 2). O exemplo é o da bobina de papel usada por um jornal. O comprador quer um papel que não rasgue durante a impressão. O único teste direto dessa qualidade é imprimir, o que consome o papel. Por isso ele mede o peso e a espessura, que são fáceis de obter e têm uma relação imperfeita com a resistência que interessa.

O desempenho de uma organização coloca o gestor na posição desse comprador. Ninguém observa diretamente a satisfação de um cliente, a capacidade de inovação de uma área ou a qualidade de uma aula. O que se registra são respostas a um questionário, número de produtos lançados e notas de prova. Cada registro substitui algo que se gostaria de conhecer e a substituição sempre deixa uma parte de fora.

Gray et al. (2015, cap. 2) chamam a atenção para o passo seguinte, em que o substituto ocupa o lugar do que substituía. Uma universidade que usa o número de artigos publicados para acompanhar a qualidade da pesquisa pode passar, depois de alguns anos, a tratar a publicação como se fosse a própria qualidade. Os autores chamam essas medidas aproximadas de *proxies*. Usar um *proxy* é inevitável em quase toda gestão. O erro está em esquecer que ele é um *proxy* e deixar de perguntar pelo que ficou de fora.

### Os sentidos da palavra desempenho

Parte da confusão vem da própria palavra desempenho, que tem mais de um sentido. Segundo Gray et al. (2015, cap. 2), ela pode indicar o resultado obtido, o modo como o trabalho foi feito ou a forma como esse trabalho é percebido por quem o avalia. Um time de futebol pode vencer jogando mal, jogar bem e perder, ou desagradar à torcida nos dois casos.

Um hospital tem o mesmo problema, porque a taxa de recuperação dos pacientes fala do resultado, o cumprimento dos protocolos fala do processo e a avaliação feita pelas famílias fala da percepção. Um diretor que pede "um indicador de desempenho do hospital" ainda não disse o que quer saber. A pergunta anterior a qualquer medida é qual desses sentidos importa para a decisão que ele precisa tomar.

## Da métrica ao indicador

Com essa base é possível definir os dois termos da aula.

**Métrica** é uma quantidade obtida por uma regra de cálculo definida. O número de pedidos entregues no mês é uma métrica, desde que esteja escrito o que conta como pedido e o que conta como entregue.

**Indicador** é uma métrica escolhida para representar um aspecto do desempenho e lida em relação a uma referência, para responder a uma pergunta. Os 2.000 pedidos do mês se tornam um indicador quando o gerente os compara com a capacidade de 2.200 pedidos do estoque para saber se a equipe suporta a demanda da volta às aulas.

A diferença está no uso. A mesma métrica pode não servir de indicador para ninguém, servir a uma pessoa ou servir a várias, com perguntas distintas. O número de pedidos pode informar o financeiro sobre a receita esperada e o estoque sobre a carga de trabalho. Uma lista de métricas, por mais completa que seja, continua muda até que alguém diga que aspecto do trabalho cada uma representa e com que será comparada.

| Elemento | Métrica | Indicador |
| --- | --- | --- |
| Exige regra de cálculo | Sim | Sim |
| Representa um aspecto do desempenho | Ainda sem essa função | Sim, e a escolha precisa ser justificada |
| Precisa de uma referência | Dispensa | Sim, como uma meta, um histórico ou um limite |
| Responde a uma pergunta | Dispensa | Sim, e a pergunta deve ser declarada |
| Exemplo | 4.100 contatos encerrados no mês | 82% dos contatos encerrados no mês, contra 78% no mês anterior, para saber se a central está absorvendo a demanda |

### O uso dos termos em outros autores

Essas definições são uma síntese do curso e você encontrará outras. Bourne e Bourne (2011, cap. 2) usam medida e indicador de desempenho como sinônimos. Croll e Yoskovitz (2013) chamam quase tudo de métrica. O guia de indicadores do Plano Plurianual brasileiro define o indicador como um instrumento que identifica, mede e descreve aspectos de uma realidade (Ministério do Planejamento, Desenvolvimento e Gestão, 2018, p. 12).

A discussão sobre o melhor vocabulário rende pouco para quem precisa decidir. O que o gestor precisa preservar é a distinção entre contar alguma coisa e usar a contagem para representar um desempenho. No primeiro caso basta que a conta esteja certa, enquanto no segundo é preciso também defender que aquela conta representa o que se diz que ela representa.

## Do conceito geral à definição operacional

Entre a ideia do que se quer medir e o número existe um trabalho de definição. Poister et al. (2015, cap. 5) mostram esse trabalho com a relação entre alunos e professores de uma universidade. A ideia é simples. Para calculá-la, alguém precisa decidir se contam os alunos de tempo parcial, os alunos a distância, os professores afastados e os professores que ocupam cargos administrativos.

Uma universidade fictícia tem 12.000 alunos, dos quais 3.000 são de tempo parcial, e 800 professores, dos quais 200 estão afastados ou em cargos administrativos. Se todos entram na conta, a relação é de 12.000 ÷ 800 = 15 alunos por professor. Se o aluno de tempo parcial conta como meio aluno e só entram os professores que estão dando aula, a relação passa a ser de 10.500 ÷ 600 = 17,5. A segunda definição se aproxima mais do que um aluno encontra na sala. A primeira aparece melhor em um folheto. Um leitor que receba apenas o número não tem como saber qual foi usada.

Uma definição operacional está completa quando duas pessoas que não conversaram entre si, com acesso aos mesmos dados, chegam ao mesmo valor. Para isso ela precisa registrar:

- **o que conta**, com o evento e a unidade, como "pedido entregue" medido em pedidos
- **o que fica fora**, como devoluções, pedidos cancelados ou entregas de amostras
- **o momento do registro**, como a saída do caminhão ou a assinatura do cliente
- **a fórmula**, com numerador e denominador
- **a fonte e quem registra**, porque um sistema automático e uma pessoa interessada no resultado erram de modos diferentes

## A forma do número

O mesmo fato pode ser expresso de várias maneiras e cada uma mostra uma parte dele. A tabela resume as formas mais comuns, a partir da discussão de Poister et al. (2015, cap. 5), com exemplos de gestão.

| Forma | Exemplo | O que mostra | O que pode esconder |
| --- | --- | --- | --- |
| Número absoluto | 47 clientes sem entrega | A escala do problema | O tamanho da base |
| Média | 3,2 dias para responder | O nível geral | Os casos extremos |
| Mediana | Metade respondida em até 2 dias | O caso típico | A gravidade dos piores casos |
| Percentual | 91% respondidos em até 3 dias | A parcela dentro do padrão | Quanto esperou quem ficou fora |
| Taxa por exposição | 20 acidentes por milhão de horas | O risco em unidades de tamanhos diferentes | O número pequeno de casos |
| Índice composto | Nota 3,6 de satisfação interna | Várias dimensões em um só valor | Qual dimensão piorou |

### A média, a mediana e o destino do dinheiro

Poister et al. (2015, cap. 5) usam a qualidade das estradas para mostrar que a escolha da estatística altera a decisão. O exemplo a seguir desenvolve a ideia deles com números fictícios, para que a conta possa ser refeita. Um gerente regional cuida de dez trechos, cada um com uma nota de irregularidade em que o valor mais alto indica a pista pior:

2, 2, 3, 3, 4, 4, 5, 5, 14, 18

A soma das notas é 60 e a média, com dez trechos, é 6,0. A mediana é calculada pelos dois valores centrais, 4 e 4, e portanto é 4,0. Com o orçamento do ano, o gerente precisa escolher entre reformar os dois piores trechos e reparar quatro trechos medianos.

No primeiro, ele reforma os dois trechos péssimos e ambos passam a ter nota 4. A soma cai para 36 e a média para 3,6. Os dois valores centrais continuam sendo 4 e 4, de modo que a mediana fica em 4,0.

No segundo, ele faz pequenos reparos nos quatro trechos de nota 4 e 5, que passam a ter nota 3. A soma cai para 54 e a média para 5,4. Os valores centrais agora são 3 e 3, o que leva a mediana para 3,0.

| Plano | Média antes | Média depois | Mediana antes | Mediana depois |
| --- | --- | --- | --- | --- |
| Reformar os dois piores | 6,0 | 3,6 | 4,0 | 4,0 |
| Reparar quatro trechos medianos | 6,0 | 5,4 | 4,0 | 3,0 |

Se a diretoria cobrar a mediana, o gerente será elogiado por deixar os dois trechos perigosos como estão. Se cobrar a média, ele terá motivo para começar por eles. Os dados são os mesmos e a escolha da estatística define onde o dinheiro será gasto.

### Quando a proporção ajuda

Croll e Yoskovitz (2013, cap. 2) defendem que uma boa métrica seja comparativa, compreensível, expressa como razão ou taxa e capaz de mudar o comportamento de quem a lê. O argumento em favor das razões é que elas já trazem uma comparação embutida. Os autores criticam as métricas de vaidade, como o total acumulado de cadastros, que só cresce e deixa o leitor satisfeito sem indicar o que fazer.

Suponha um serviço com 10.000 cadastros, dos quais 4.000 usaram o produto no último mês. Um ano depois são 12.000 cadastros e 3.600 usuários ativos. O gráfico de cadastros sobe 20%, enquanto o percentual de ativos cai de 4.000 ÷ 10.000 = 40% para 3.600 ÷ 12.000 = 30%. Quem apresenta apenas o primeiro gráfico comemora a perda de 400 usuários.

A taxa também corrige comparações entre unidades de tamanhos diferentes. A filial A teve 4 acidentes em 100 mil horas trabalhadas e a filial B teve 6 em 300 mil. Pelo número absoluto, B é a mais perigosa. Por milhão de horas trabalhadas, A tem 40 acidentes e B tem 20. O risco de quem trabalha em A é o dobro, embora com poucos eventos essa diferença ainda precise ser confirmada em um período maior.

### Quando o número absoluto é necessário

A preferência por razões tem limite. Uma operadora que informa 99,9% de sucesso em um milhão de chamadas deixou de completar 1.000 delas. Para quem responde pelo serviço de emergência, o percentual esconde justamente o que interessa. A posição adotada neste curso é que a forma depende da decisão. As razões e taxas servem para comparar, enquanto o número absoluto serve para dimensionar o dano e o esforço necessário para corrigi-lo. A média precisa vir com a distribuição sempre que os casos extremos forem o problema.

## Validade e confiabilidade

Duas propriedades permitem avaliar se um indicador merece ser usado. Elas vêm da pesquisa científica e aparecem em Poister et al. (2015, cap. 5) aplicadas à gestão.

A **confiabilidade** trata do erro aleatório. Um indicador confiável produz resultados parecidos quando a mesma situação é medida de novo ou por outra pessoa. Se dois supervisores classificam as mesmas 100 reclamações e discordam em 30 delas, a gravidade média das reclamações varia conforme quem estava de plantão.

A **validade** trata do desvio sistemático, e um indicador válido representa aquilo que afirma representar. As ocorrências registradas pela polícia, por exemplo, medem apenas os crimes comunicados. Como muitas vítimas não procuram a delegacia, o número fica sempre abaixo do total de crimes cometidos. Ele também pode subir quando a população passa a confiar mais na polícia e registra o que antes calava.

As duas propriedades são independentes, como mostra a balança que marca sempre dois quilos a mais, confiável no resultado e inválida como medida do peso. Esse é o caso mais difícil de perceber em um painel, porque a regularidade do número transmite segurança. O erro aleatório aparece como oscilação e chama atenção, enquanto o erro sistemático se repete todo mês com o mesmo sinal e passa por verdade.

| Situação | Sinal no painel | Teste possível |
| --- | --- | --- |
| Pouco confiável | O valor oscila sem que nada tenha mudado no trabalho | Pedir a duas pessoas que meçam os mesmos casos e comparar |
| Confiável e inválido | O valor é estável e discorda do que se vê no campo | Procurar uma segunda fonte, de preferência com o cliente do processo |
| Confiável e válido | O valor é estável e muda quando o trabalho muda | Verificar se ele acompanhou uma mudança conhecida |

## Um exemplo completo na central de atendimento

A resolução no primeiro contato é um dos indicadores mais usados em centrais de atendimento. Ela procura responder se o problema do cliente foi resolvido sem que ele precisasse ligar de novo. Marr (2012, cap. 55) apresenta uma central que recebeu 200 mil ligações em um mês para tratar 150 mil solicitações e a mede de três maneiras.

A primeira usa a estatística das chamadas. Como cada solicitação precisa de ao menos uma ligação, as 50 mil ligações excedentes são tratadas como repetição e o indicador é 150.000 ÷ 200.000 = 75%. O dado sai pronto do sistema e por isso é o mais barato dos três.

A segunda usa o registro dos atendentes, que marcam ao final da ligação se o problema foi resolvido, com resultado de 78%. A terceira usa uma pesquisa com os clientes depois da ligação, que chega a 72%.

| Fonte | Resultado | Pergunta que de fato responde | Principal limite |
| --- | --- | --- | --- |
| Estatística de chamadas | 75% | Quantas ligações foram necessárias por solicitação? | Supõe que toda ligação excedente repete a anterior |
| Registro do atendente | 78% | O atendente considera o caso resolvido? | Quem registra tem interesse no resultado |
| Pesquisa com o cliente | 72% | O cliente acredita que o caso foi resolvido? | O cliente pode descobrir depois que não foi |

O limite da terceira linha merece atenção. Uma cobrança indevida só está corrigida quando a fatura seguinte chega com o valor certo. Marr recomenda perguntar de novo depois desse prazo e informa que, em média, 67% dos clientes acreditam que o problema foi resolvido e que em 20% desses casos a solução não se confirma. A conta que segue dessas duas informações é 67% × (1 − 0,20) = 53,6%. Entre a crença do cliente no dia da ligação e a solução confirmada existe uma diferença de mais de 13 pontos.

Agora imagine o gerente dessa central com verba para um único projeto. Com o registro dos atendentes no painel, ele vê 78% e conclui que a equipe vai bem. Com a pesquisa feita depois da fatura, ele descobre que os atendentes prometem uma correção que o setor de cobrança não executa. No primeiro caso o dinheiro iria para o treinamento de atendentes que já trabalham bem, enquanto no segundo iria para o setor de cobrança, onde o erro acontece.

Uma solução razoável combina duas fontes com funções declaradas. A estatística de chamadas acompanha a tendência todos os dias, porque é barata e estável. A pesquisa depois do prazo de confirmação, feita com uma amostra, mostra o nível real de resolução a cada mês. Se as duas começarem a se afastar, a gerência sabe que algo mudou no modo de registrar ou no modo de resolver.

## Aplicação ao seu trabalho

Escolha um indicador que você recebe ou produz todo mês. O ideal é um número que já tenha sido usado em alguma reunião para justificar uma decisão. Responda às perguntas abaixo por escrito, porque a dificuldade de escrever a resposta costuma revelar o que ninguém definiu.

| Pergunta | O que registrar |
| --- | --- |
| Que aspecto do desempenho ele representa? | Uma frase com o que você gostaria de conhecer, sem mencionar o número |
| Que pergunta ele responde? | A pergunta e a pessoa que a faz |
| O que conta e o que fica fora? | O evento, a unidade e as exclusões |
| Em que momento o dado é registrado e por quem? | O ponto do processo, o sistema ou a pessoa |
| Qual é a fórmula? | Numerador, denominador e período |
| Com o que ele é comparado? | Histórico, limite, meta ou outra unidade |
| O que ele esconde? | Ao menos um caso real que o número não mostrou |

Um exemplo preenchido ajuda a calibrar o nível de detalhe. Uma analista de recursos humanos acompanha o percentual de treinamentos concluídos, e o aspecto que interessa é se as pessoas sabem operar o novo sistema de compras. A pergunta vem da diretora de suprimentos, que quer saber se pode desligar o sistema antigo. Conta como concluído o curso em que o funcionário abriu todas as telas, e ficam fora os terceirizados, que fazem um terço das compras. O dado vem da plataforma de ensino no momento em que a última tela é aberta. O percentual esconde que abrir a tela não exige ler, muito menos operar o sistema.

A analista não precisa abandonar o número. Ela pode manter o percentual para cobrar as inscrições e acrescentar outra medida, como a parcela de pedidos de compra feitos no sistema novo sem ajuda do suporte. Essa segunda medida fica mais perto do que a diretora precisa saber antes de desligar o sistema antigo.

## Exercícios

**1.** Uma loja virtual informa em seu painel "15.400 pedidos no mês". Explique por que esse número é uma métrica e escreva uma versão dele que funcione como indicador, com pergunta e referência.

**2.** Uma equipe de suporte recebeu 200 chamados, dos quais 180 foram resolvidos em 1 dia e 20 foram resolvidos em 31 dias. Calcule a média, a mediana e o percentual resolvido em até 3 dias. Diga qual das três formas você apresentaria a um diretor preocupado com cancelamentos de contrato e por quê.

**3.** Uma empresa mede a inovação pelo valor investido em pesquisa e desenvolvimento, com um dado que vem da contabilidade, é auditado e quase não tem erro. Avalie a confiabilidade e a validade do indicador.

**4.** Duas filiais disputam o prêmio de segurança. A primeira teve 3 acidentes em 60 mil horas trabalhadas e a segunda teve 9 acidentes em 450 mil horas. Compare as duas pelo número absoluto e pela taxa por milhão de horas trabalhadas. Que cuidado você tomaria antes de entregar o prêmio?

**5.** Depois de uma campanha que pediu aos funcionários que relatassem quase acidentes, uma fábrica passou de 12 para 48 relatos por mês. O gerente quer cancelar a campanha porque "a segurança piorou". O que você diria a ele e que outro dado pediria?

### Respostas comentadas

**1.** O número tem uma regra de cálculo implícita e nada mais. Ele ainda não representa um aspecto do desempenho nem está sendo comparado. Uma versão possível é "15.400 pedidos no mês, 77% da capacidade de 20.000 do centro de distribuição, para decidir se é preciso contratar temporários em novembro". Outras respostas são corretas quando trazem a pergunta e a referência. Falta ainda verificar a definição, a começar pela inclusão ou exclusão dos pedidos cancelados na conta.

**2.** A soma dos tempos é 180 × 1 + 20 × 31 = 800 dias. A média é 800 ÷ 200 = 4 dias. A mediana é 1 dia, porque os valores centrais estão no grupo rápido. O percentual em até 3 dias é 180 ÷ 200 = 90%. Nenhuma das três medidas revela sozinha que 20 clientes esperaram um mês. A média de 4 dias sequer corresponde a algum caso real. Para um diretor preocupado com cancelamentos, o melhor é o percentual acompanhado do número absoluto e do tempo de quem ficou fora do padrão, isto é, "90% em até 3 dias e 20 clientes esperando 31 dias".

**3.** A confiabilidade é alta, porque duas pessoas com os mesmos registros chegam ao mesmo valor. A validade é baixa. O investimento é um insumo e representa o esforço de inovar. Uma empresa pode gastar muito em projetos que nunca chegam ao mercado, enquanto outra inova bastante com pouco dinheiro. Gray et al. (2015, cap. 4) usam esse mesmo caso para mostrar uma medida que falha no teste de medir o que pretende. A auditoria do dado não corrige o problema, porque confere a conta e deixa sem exame a interpretação dela.

**4.** Pelo número absoluto, a primeira filial parece melhor, com 3 acidentes contra 9. Pela taxa, ela tem 3 ÷ 0,06 = 50 acidentes por milhão de horas e a segunda tem 9 ÷ 0,45 = 20. O risco individual é maior na primeira. Antes do prêmio, convém verificar se as duas registram os mesmos tipos de acidente, se o período é longo o suficiente para que um único evento não mude a ordem e se o próprio prêmio não estimula a esconder ocorrências.

**5.** O indicador mede relatos e o aumento era o efeito esperado da campanha. O número de relatos representa a disposição das pessoas para avisar e só indiretamente o perigo existente na fábrica. Para saber se a segurança piorou, o gerente precisa olhar os acidentes com afastamento no mesmo período ou uma inspeção independente das áreas. Cancelar a campanha faria o número cair e eliminaria a informação que permite agir antes do acidente.

## Resumo para consulta

- Todo número de gestão resulta de escolhas sobre o que contar, o que excluir, quando registrar e como calcular.
- A métrica é uma quantidade com regra de cálculo definida. O indicador é uma métrica usada para representar um aspecto do desempenho, com referência e pergunta.
- Quase todo indicador é um substituto do que se quer conhecer. O substituto é aceitável enquanto se sabe o que ele deixa de fora.
- A forma do número depende da decisão. A média, a mediana, a taxa e o número absoluto respondem a perguntas diferentes.
- Um indicador confiável pode ser inválido. O teste mais útil é procurar uma segunda fonte, de preferência com quem recebe o resultado do trabalho.

A aula seguinte trata dos KPIs. Ela parte de um indicador já bem definido e pergunta para quem, e para que decisão, ele é importante a ponto de merecer atenção especial.

## Para saber mais

- **Gray et al. (2015), capítulos 2 e 4.** O capítulo 2 discute os sentidos de desempenho e o que acontece quando a medida aproximada toma o lugar do que ela aproximava. O capítulo 4 traz as mortes no trânsito e muitos outros casos de definição.
- **Poister et al. (2015), capítulo 5.** É a leitura mais completa sobre formas do número, confiabilidade e validade. Os exemplos são do setor público e se adaptam bem a empresas.
- **Croll e Yoskovitz (2013), capítulo 2.** O texto é direto e foi escrito para *startups*. Leia a defesa das razões com a ressalva feita nesta aula.
- **Marr (2012), capítulo 55.** A ficha da resolução no primeiro contato mostra as fórmulas e os custos de cada forma de medir.

Os livros estão em inglês. A leitura deles é complementar e o conteúdo necessário para a disciplina está neste texto.

## Referências

Austin, R. D. (1996). *Measuring and managing performance in organizations*. Dorset House.

Bourne, M., & Bourne, P. (2011). *Handbook of corporate performance management*. Wiley.

Croll, A., & Yoskovitz, B. (2013). *Lean analytics: Use data to build a better startup faster*. O'Reilly Media.

Gray, D., Micheli, P., & Pavlov, A. (2015). *Measurement madness: Recognizing and avoiding the pitfalls of performance measurement*. Wiley.

Marr, B. (2012). *Key performance indicators (KPI)*. Pearson.

Ministério do Planejamento, Desenvolvimento e Gestão. (2018). *Guia metodológico para indicadores PPA 2016-2019: Orientações básicas aplicadas à metodologia do Plano Plurianual* (3ª ed.). https://www.gov.br/economia/pt-br/assuntos/planejamento-e-orcamento/plano-plurianual-ppa/arquivos/ppas-anteriores/ppa-2016-2019/guia_indicadores_ppa.pdf

Poister, T. H., Aristigueta, M. P., & Hall, J. L. (2015). *Managing and measuring performance in public and nonprofit organizations: An integrated approach* (2nd ed.). Jossey-Bass.
