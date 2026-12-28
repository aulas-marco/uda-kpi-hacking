# Aplicação prática da distribuidora de material escolar

*KPI Hacking, aplicação prática. Material de leitura e consulta.*

Uma empresa tem um painel com 23 indicadores e quase todos estão dentro da meta. No mesmo ano, 52 dos seus 400 clientes foram embora. A direção tem R$ 300 mil para resolver o problema, três propostas na mesa e um relatório que não ajuda a escolher entre elas.

Este texto apresenta o caso, pede uma decisão e depois a desenvolve passo a passo. A empresa é fictícia e todos os números foram criados para a disciplina. A primeira parte contém o problema e pode ser resolvida sem consultar a segunda, que traz a solução comentada. O melhor uso do material é escrever a sua resposta antes de avançar, mesmo incompleta, porque a comparação entre as duas ensina mais do que a leitura da solução.

Ao final, você deve conseguir partir de uma decisão, examinar os indicadores existentes, calcular um indicador que represente o que o cliente recebe, comparar alternativas de investimento e registrar o KPI escolhido em um contrato.

## Conceitos usados no caso

Quem leu as seis aulas pode seguir para o problema. A tabela retoma os conceitos necessários para quem começa por aqui.

| Conceito | Definição |
| --- | --- |
| Métrica | Quantidade obtida por uma regra de cálculo definida |
| Indicador | Métrica escolhida para representar um aspecto do desempenho e comparada com uma referência, para responder a uma pergunta |
| KPI | Indicador cuja variação altera uma decisão importante para um objetivo declarado, em um nível de gestão e em um horizonte definidos |
| Validade | Qualidade do indicador que representa aquilo que afirma representar |
| Eficiência | Relação entre o que foi produzido e os recursos usados |
| Eficácia | Grau em que o planejado foi alcançado |
| Efetividade | Mudança produzida para quem deveria ser beneficiado |
| Linha de base | Desempenho atual do processo |
| Mínimo, estimativa e desafio | O nível que exige ação imediata, o resultado mais provável e o nível que exige trabalhar de outra forma |
| Mapa de sucesso | Desenho que liga um objetivo às condições para alcançá-lo, testado pela pergunta "por que isso está aqui?" |
| Contrapeso | Segundo indicador que denuncia o atalho mais provável do primeiro |

## O problema

### A empresa e o painel

A distribuidora entrega material escolar para 400 lojas em um estado. Cada loja tem um contrato anual, renovado ou encerrado ao fim do período. A empresa recebe o pedido, separa os itens no estoque, entrega com frota própria e atende dúvidas e reclamações em uma central telefônica.

O painel mensal tem 23 indicadores. Os oito mais comentados nas reuniões são estes:

| Indicador | Resultado do mês | Referência | Situação |
| --- | --- | --- | --- |
| Pedidos entregues | 2.000 | 1.900 | Verde |
| Pedidos entregues no prazo | 97% | 95% | Verde |
| Custo médio por pedido | R$ 38 | Até R$ 40 | Verde |
| Contatos recebidos na central | 5.000 | Sem referência | Informativo |
| Contatos resolvidos, segundo o atendente | 82% (4.100) | 80% | Verde |
| Tempo médio de atendimento | 4 minutos | Até 5 minutos | Verde |
| Funcionários treinados no ano | 100% | 100% | Verde |
| Lojas que não renovaram no ano | 52 (13%) | Até 8% | Vermelho |

### A decisão em discussão

A direção reservou R$ 300 mil para uma única frente. As propostas são:

- **ampliar a frota**, com mais veículos e motoristas, para acabar com os atrasos
- **criar uma conferência no estoque**, com pessoas e leitores de código de barras, para verificar cada pedido antes do embarque
- **reforçar a central de atendimento**, com mais atendentes e um sistema novo

Cada diretor defende a sua área. O de logística lembra que a pontualidade é o que o cliente mais cobra. O de atendimento mostra que a central recebeu 5.000 contatos para 2.000 pedidos. O do estoque informa que não existe no painel nenhum indicador sobre os itens embarcados e que por isso ninguém falou do assunto.

### Os dados que faltavam no painel

Uma analista levantou duas informações adicionais. A primeira veio dos comprovantes de entrega do mês:

| Situação do pedido | Quantidade |
| --- | --- |
| Entregues com atraso | 60 |
| Entregues com item faltante ou trocado | 240 |
| Com os dois problemas, já incluídos nas duas linhas anteriores | 20 |

A segunda veio de uma pesquisa com 400 pessoas que tinham procurado a central. Destas, 248 disseram que o problema foi resolvido.

### O que você deve entregar

1. A indicação de onde investir os R$ 300 mil, com o cálculo que sustenta a escolha.
2. Uma lista de até quatro KPIs, com o responsável por cada um e a decisão que ele apoia.
3. O contrato de um desses KPIs, com os seis itens da tabela abaixo.
4. A suposição mais fraca do seu raciocínio e um modo de verificá-la.

| Item do contrato | Seu registro |
| --- | --- |
| 1. Decisão e objetivo | |
| 2. Definição | |
| 3. Referência | |
| 4. Responsável e condição de ação | |
| 5. Comportamento e contrapeso | |
| 6. Prazo de validade | |

### Perguntas de apoio

Use estas perguntas se o trabalho travar. Elas seguem uma ordem possível, sem ser a única.

- Que objetivo está em risco, e qual dos indicadores do painel fala dele?
- O que uma loja espera receber quando faz um pedido? O painel mostra isso?
- Quantos pedidos chegaram sem nenhum problema?
- Qual seria o melhor resultado possível de cada proposta?
- Quem informou que os contatos foram resolvidos?
- Se você fosse cobrado apenas pelo KPI que escolheu, como o melhoraria sem melhorar o serviço?

**Pare aqui e escreva a sua resposta antes de continuar.**

## A solução comentada

### Passo 1. A decisão e o objetivo

O caso contém uma decisão verdadeira. Existem três alternativas, ninguém sabe ao certo qual é a melhor, uma escolha errada desperdiça R$ 300 mil e a direção tem o poder de escolher. São os requisitos que Hubbard (2014, cap. 4) propõe para reconhecer uma decisão.

O objetivo é manter as lojas atuais. A direção considerava aceitável perder 8% da base, ou 32 lojas, e perdeu 52, com uma diferença de 20 lojas em um ano. Esse é o único indicador vermelho do painel e o único que descreve o que o cliente decidiu fazer.

Começar pela decisão evita um desvio comum, o de discutir se 97% de pontualidade é bom ou se 4 minutos de ligação é muito. Essas perguntas podem esperar até que se saiba se a pontualidade e a duração da ligação têm influência sobre a saída das lojas.

### Passo 2. O mapa

O desenho parte do objetivo e pergunta como ele pode ser alcançado.

```
Manter as lojas atuais
├── A loja recebe bem o que pediu
│   ├── O pedido chega no prazo
│   └── O pedido chega completo e correto
├── A loja tem os seus problemas resolvidos
└── As condições comerciais continuam atraentes
```

O painel acompanha o prazo e não tem nada sobre o conteúdo do pedido nem sobre preço. A central aparece com três indicadores, dois deles sobre volume e duração. Os números verdes descrevem partes do serviço que a empresa já sabia medir.

O mapa é uma hipótese. Ele supõe que lojas bem atendidas renovam o contrato, o que parece razoável, ainda não foi verificado e será retomado no último passo.

### Passo 3. A medida do que a loja recebe

Uma loja de material escolar em fevereiro precisa dos cadernos certos no dia certo. Um pedido pontual com metade dos itens trocados não resolve o problema dela. Marr (2012, cap. 42) descreve um indicador que junta as duas exigências, a entrega completa e no prazo. No caso, ele é chamado de **pedido perfeito**, o que chega completo, correto e no prazo, segundo a conferência da própria loja.

O cálculo começa pelas falhas. Somar 60 e 240 contaria duas vezes os 20 pedidos que tiveram os dois problemas.

- Pedidos com alguma falha: 60 + 240 − 20 = 280
- Pedidos perfeitos: 2.000 − 280 = 1.720
- Percentual de pedido perfeito: 1.720 ÷ 2.000 = 86%

O painel dizia 97% e as lojas encontravam 86%, com aproximadamente um em cada sete pedidos chegando com problema. Os dois números estão certos, e o primeiro responde a uma pergunta mais estreita do que a que a loja faz.

### Passo 4. A comparação entre as propostas

A forma mais simples de comparar é calcular o melhor resultado que cada proposta poderia alcançar.

| Proposta | O que ela eliminaria no melhor caso | Falhas restantes | Pedido perfeito no melhor caso |
| --- | --- | --- | --- |
| Ampliar a frota | Os 60 atrasos | 240 com erro de item | 1.760 ÷ 2.000 = 88% |
| Conferência no estoque | Os 240 erros de item | 60 com atraso | 1.940 ÷ 2.000 = 97% |
| Reforçar a central | Nenhuma falha de entrega | 280 | 86% |

Os 20 pedidos com os dois problemas explicam por que a frota rende apenas dois pontos. Mesmo que cheguem no horário, eles continuam com o item errado.

Nenhuma proposta atinge o seu melhor caso, e um diretor atento vai dizer que a conferência deixa passar alguns erros. A objeção pode ser calculada com os mesmos dados. Separados sem repetição, são 40 pedidos só com atraso, 220 só com erro e 20 com os dois. Se a conferência eliminar 60% dos erros, sobram:

- 40 pedidos só com atraso
- 40% de 220, ou 88 pedidos só com erro
- os mesmos 20 pedidos que atrasaram, agora com ou sem erro

São 148 falhas e o pedido perfeito chega a 1.852 ÷ 2.000 = 92,6%. Com apenas metade dos erros eliminados, sobram 40 + 110 + 20 = 170 falhas e o resultado é 91,5%.

Também é possível descobrir a partir de que ponto a frota seria melhor. A frota perfeita deixa 240 falhas. A conferência deixa 60 mais a parte dos 220 erros que escapar. As duas empatam quando escapam 180 dos 220, isto é, quando a conferência elimina apenas 40 erros, ou 18%. Qualquer conferência que encontre mais de um erro em cada cinco supera uma frota que nunca atrase. A decisão a favor do estoque fica firme mesmo com uma estimativa ruim sobre a sua eficácia.

### Passo 5. O custo por resultado

O painel informa um custo de R$ 38 por pedido, abaixo do teto de R$ 40. A conta divide o gasto por todos os pedidos, inclusive os que chegaram errados.

- Gasto total: 2.000 × R$ 38 = R$ 76.000
- Custo por pedido perfeito: R$ 76.000 ÷ 1.720 ≈ R$ 44,19

A empresa gasta R$ 44,19 para fazer uma entrega que funciona. O primeiro número é uma medida de eficiência sobre um produto, o pedido embarcado, enquanto o segundo aproxima o gasto do resultado que interessa à loja. Uma redução de custo obtida com menos gente na separação melhoraria o primeiro e pioraria o segundo.

O cálculo ainda está incompleto. Ele deixa de fora o custo de recolher o item trocado, fazer outra entrega e atender a ligação da loja. Esses valores não estão no caso e valeria a pena levantá-los, porque ajudariam a estimar em quanto tempo o investimento se paga.

### Passo 6. A central de atendimento

A central registrou 4.100 contatos resolvidos em 5.000, ou 82%. Na pesquisa, 248 de 400 pessoas disseram que o problema foi resolvido, ou 62%. A diferença de 20 pontos tem uma explicação provável na fonte do dado, porque quem registra a solução é o atendente, que pode considerar resolvido o caso que encaminhou para outro setor.

Antes de investir no atendimento, a empresa precisa corrigir essa medida. Há também uma pergunta sobre a origem dos contatos. Se boa parte das 5.000 ligações for causada por pedidos errados, a conferência no estoque vai reduzir o movimento da central. Contratar atendentes agora seria pagar para administrar um problema que pode diminuir em poucos meses.

A pesquisa também tem limites, porque ouviu 400 pessoas e o caso deixa sem explicação como foram escolhidas. Se responderam apenas as mais irritadas, os 62% estão abaixo da realidade, e só uma amostra sorteada permitiria usar o número com segurança.

### Passo 7. A escolha dos KPIs

A recomendação é investir na conferência do estoque e acompanhar quatro KPIs. Eles têm públicos e prazos diferentes, porque apoiam decisões diferentes.

| KPI | Quem decide | Frequência | Decisão que apoia |
| --- | --- | --- | --- |
| Erros de separação por mil itens conferidos | Supervisor do estoque | Diária | Corrigir a posição de um produto, orientar uma equipe ou parar um embarque |
| Percentual de pedido perfeito | Gerente de operações | Semanal | Onde concentrar a correção, entre separação, rota e fornecedores |
| Contatos resolvidos segundo a loja, por amostra | Chefia da central | Mensal | Treinar atendentes ou cobrar solução de outro setor |
| Lojas que não renovaram, por motivo e porte | Direção | Mensal, com decisão semestral | Manter a estratégia, rever preços ou mudar o serviço |

Os quatro formam uma cadeia, em que menos erros de separação aumentam o pedido perfeito, e o pedido perfeito e os problemas resolvidos devem aumentar a renovação. O primeiro indicador ainda não existe, porque o caso traz pedidos com erro e não traz itens. Ele começa com algumas semanas de medição para formar a linha de base, sem meta.

O destino dos outros indicadores do painel também faz parte da resposta.

| Indicador atual | Tratamento | Razão |
| --- | --- | --- |
| Pedidos entregues | Fica como informação | Dimensiona equipe e estoque |
| Entregues no prazo | Fica com a equipe de logística | Já faz parte do pedido perfeito |
| Custo por pedido | Fica com finanças, ao lado do custo por pedido perfeito | É eficiência e precisa de uma medida de resultado ao lado |
| Contatos recebidos | Fica com a central, separado por motivo | A queda por motivo mostrará o efeito da conferência |
| Resolvidos segundo o atendente | Sai | A fonte tem interesse no resultado |
| Tempo médio de atendimento | Fica para dimensionar a equipe | Como cobrança, estimularia encerrar a ligação antes da solução |
| Funcionários treinados | Sai do painel da direção | Mede uma atividade sem ligação verificada com o objetivo |

### Passo 8. O contrato do pedido perfeito

| Item | Registro |
| --- | --- |
| **1. Decisão e objetivo** | O gerente de operações decide, a cada semana, onde concentrar a correção das falhas de entrega. O objetivo é manter as lojas atuais, com perda de até 8% ao ano |
| **2. Definição** | Pedidos entregues completos, com os itens corretos e até a data prometida na confirmação, divididos pelo total de pedidos com entrega prevista na semana. A loja confere e registra no recebimento, com prazo de 24 horas para corrigir. O pedido cancelado pela loja antes do embarque fica fora. O pedido parcial conta como falha, mesmo com aviso prévio |
| **3. Referência** | Linha de base de 86%, com um mês de dados, a confirmar com mais dois meses. Mínimo de 90%, estimativa de 92% e desafio de 95% para o primeiro ano, já com a conferência em funcionamento |
| **4. Responsável e condição de ação** | Gerente de operações. Abaixo de 90% por duas semanas seguidas, depois do terceiro mês de conferência, ele reúne estoque e logística em até dois dias e apresenta a causa principal |
| **5. Comportamento e contrapeso** | O atalho mais provável é mudar a data prometida ou retirar do pedido o item em falta. O contrapeso é o número de pedidos alterados pela empresa depois da confirmação |
| **6. Prazo de validade** | Revisão em doze meses. O indicador será trocado se as lojas com mais pedidos perfeitos não renovarem mais do que as outras |

As metas têm uma justificativa que pode ser conferida no passo 4. A estimativa de 92% corresponde a uma conferência que elimina entre 50% e 60% dos erros, enquanto o desafio de 95% exigiria eliminar mais ou também reduzir os atrasos. Com todos os erros eliminados e os atrasos como estão, o limite é 97%.

A definição merece uma leitura cuidadosa. A referência à data prometida na confirmação impede a renegociação posterior, e a regra do pedido parcial impede que o item em falta desapareça da conta. A conferência feita pela loja evita que o estoque avalie o próprio trabalho e cria outro risco, o de a loja deixar de preencher. Por isso, a parcela de entregas sem conferência registrada precisa ser acompanhada nos primeiros meses.

### Passo 9. A suposição mais fraca

O raciocínio inteiro depende de uma ligação que os dados do caso não provam, a de que as lojas saíram por causa dos erros nos pedidos. Elas podem ter saído por preço, por fechamento ou porque um concorrente ofereceu prazo maior de pagamento.

A primeira providência, antes de gastar os R$ 300 mil, é conversar com as 52 lojas que saíram. São poucas ligações, com custo baixo diante do investimento. Se a maioria citar preço, a conferência continuará sendo uma boa melhoria e deixará de ser a resposta para o objetivo declarado.

A segunda providência é usar os dados que a empresa já tem. A analista pode calcular o pedido perfeito de cada loja no último ano e comparar a renovação entre os grupos, como faz o exercício 1 das atividades de continuação.

## Outras respostas aceitáveis

O caso admite mais de uma boa resposta. O que se avalia é a coerência entre a decisão, os dados e os indicadores.

- **Adiar o investimento por um mês e ouvir as 52 lojas.** É uma resposta forte, desde que indique o que seria feito com cada resultado da conversa.
- **Dividir a verba entre conferência e pesquisa com clientes.** O enunciado fala em uma única frente, e a proposta precisa argumentar que a pesquisa custa pouco e protege a decisão.
- **Escolher três KPIs.** Uma lista menor é aceitável se a renovação de contratos e o pedido perfeito estiverem nela.
- **Investir na frota.** É difícil de sustentar com os números disponíveis. Exigiria mostrar que o atraso pesa muito mais do que o erro na decisão da loja, o que pediria um dado que o caso não fornece.
- **Investir na central.** Também é difícil de sustentar, porque a proposta atua depois da falha. Ganharia força se as lojas que saíram apontassem o atendimento como motivo principal.

### Erros frequentes

| Erro | O que ele revela |
| --- | --- |
| Usar 300 falhas e chegar a 85% | A dupla contagem dos 20 pedidos |
| Escolher a frota porque a pontualidade é "o mais importante" | A opinião de um diretor tomada como dado |
| Propor oito ou dez KPIs | A seleção foi adiada e será feita por quem lê o painel |
| Adotar 95% de pedido perfeito como meta por ser "padrão do mercado" | Um parâmetro externo usado sem verificar a capacidade |
| Manter a resolução registrada pelo atendente | A validade do dado ficou sem exame |
| Concluir que os erros causaram a saída das lojas | Uma hipótese tratada como fato |

## Exercícios de continuação

**1.** A analista separou as 400 lojas pelo percentual de pedido perfeito que receberam no ano. Calcule a taxa de não renovação de cada grupo e diga se o resultado confirma o mapa.

| Grupo | Lojas | Não renovaram |
| --- | --- | --- |
| 95% ou mais de pedidos perfeitos | 100 | 5 |
| Entre 80% e 95% | 200 | 22 |
| Menos de 80% | 100 | 25 |

**2.** Um ano depois da conferência, o pedido perfeito está em 92%, os pedidos alterados depois da confirmação subiram de 30 para 190 por mês e 50 lojas não renovaram. O gerente de operações pede o bônus pela meta atingida. Diga o que você responderia a ele e que dado pediria antes.

**3.** O diretor de atendimento propõe premiar os atendentes pela resolução informada pela loja. Examine a proposta e sugira uma forma de reconhecer a equipe com menos risco.

**4.** Transponha o caso para a sua organização. Identifique um indicador verde que convive com um resultado ruim para o cliente, escreva o equivalente ao pedido perfeito e diga que dado precisaria ser coletado.

### Respostas comentadas

**1.** As taxas são de 5%, 11% e 25%. As lojas mal servidas saem cinco vezes mais do que as bem servidas, resultado coerente com o mapa e ainda insuficiente para provar a causa. As lojas com poucos pedidos perfeitos podem ser também as menores ou as mais distantes, com outros motivos para sair. O próximo passo é repetir a comparação entre lojas de porte e região parecidos. Uma conta ajuda a dimensionar o ganho. Se todas tivessem a taxa de 5% do primeiro grupo, sairiam 20 lojas por ano, abaixo do limite de 32.

**2.** O contrapeso mostra que parte da melhora veio da alteração dos pedidos. São 160 alterações a mais por mês, em 2.000 pedidos, ou 8%. O ganho no indicador foi de 6 pontos, o que levanta a possibilidade de que nenhum pedido tenha melhorado de fato. A perda de 50 lojas, quase igual à anterior, aponta na mesma direção. Antes de qualquer bônus, é preciso recalcular o pedido perfeito com a data e os itens da primeira confirmação. Convém também examinar a regra que tornou o atalho vantajoso, porque a equipe respondeu ao que foi cobrado.

**3.** O prêmio dá ao atendente um motivo para influenciar quem responde ou para pedir uma avaliação favorável. Também o cobra por soluções que dependem do estoque e da cobrança. Uma alternativa é usar a resolução informada pela loja para melhorar o processo, com clientes sorteados pelo sistema, e reconhecer a equipe pela qualidade do encaminhamento e pelas causas de problema que ela ajudou a identificar.

**4.** A resposta é pessoal. Um bom exercício apresenta um indicador que olha para uma atividade interna, uma definição do que o cliente considera um serviço correto e uma fonte de dados independente de quem é avaliado. Em uma clínica, por exemplo, o indicador verde pode ser a ocupação da agenda e o equivalente ao pedido perfeito seria a consulta que começou em até quinze minutos do horário, com os exames disponíveis. O dado a coletar seria o horário de início da consulta, registrado pelo próprio paciente em um formulário rápido na saída.

## Roteiro para usar em outros casos

1. Escreva a decisão, as alternativas e quem decide.
2. Declare o objetivo e encontre no painel o indicador que fala dele.
3. Desenhe o mapa e marque os ramos sem medida.
4. Defina o que o cliente considera um resultado correto e calcule a parcela que o alcança.
5. Compare o melhor caso de cada alternativa e depois um caso realista.
6. Descubra a partir de que valor a escolha mudaria.
7. Verifique quem produz cada dado e que interesse tem nele.
8. Escolha poucos KPIs, cada um com dono, prazo e decisão.
9. Preencha o contrato e tente burlar o indicador.
10. Escreva a suposição mais fraca e a forma mais barata de testá-la.

Para encerrar a disciplina, há uma ação que cabe na próxima semana de trabalho de qualquer gestor. Escolha um indicador do seu painel para o qual ninguém consiga nomear uma decisão e proponha retirá-lo. A conversa que essa proposta provoca costuma mostrar o que as pessoas realmente usam para decidir.

## Para saber mais

- **Hubbard (2014), capítulo 4.** Mostra como transformar um pedido vago de medição em uma decisão com alternativas.
- **Marr (2012), capítulo 42.** Traz a ficha da entrega completa e no prazo, com um exemplo de cálculo semelhante ao do caso.
- **Gray et al. (2015), capítulo 7.** Reúne casos de indicadores que melhoraram por um atalho, úteis para o quinto item do contrato.

Os livros estão em inglês. A leitura deles é complementar e o conteúdo necessário para resolver o caso está neste texto.

## Referências

Gray, D., Micheli, P., & Pavlov, A. (2015). *Measurement madness: Recognizing and avoiding the pitfalls of performance measurement*. Wiley.

Hubbard, D. W. (2014). *How to measure anything: Finding the value of intangibles in business* (3rd ed.). Wiley.

Marr, B. (2012). *Key performance indicators (KPI)*. Pearson.
