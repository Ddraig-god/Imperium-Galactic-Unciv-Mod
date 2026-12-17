# Imperium Galactic — Mod espacial para Unciv

Mod de extensão para o **Unciv** (o jogo 4X gratuito inspirado em Civilization), com identidade original do **Imperium Galactic**: impérios interestelares disputando uma galáxia, com o **Império da Humanidade** — liderado pela Imperatriz Helena Terranova — como protagonista.

> Ouro = créditos na narrativa. Cidades = colônias/sistemas. Na fase espacial, frotas dominam o mar e o céu, um exército terrestre espacial conquista a terra e naves hover/antigravidade voam sobre terra e água.

## Tipo de mod: extensão (e por quê)

Este é um **mod de extensão** (`"isBaseRuleset": false` em `jsons/ModOptions.json`), não um ruleset completo. Ele **adiciona** conteúdo ao ruleset base do Unciv em vez de substituí-lo.

Motivo: a documentação oficial de modding do Unciv recomenda começar por mods de extensão, porque um base ruleset precisa substituir tudo (terrenos, eras, nações, unidades, construções, tipos de unidade, geração de mapa etc.) e qualquer arquivo faltando pode quebrar a partida. Com a extensão, o jogo continua jogável do início ao fim: você desenvolve seu império normalmente e, ao chegar nas tecnologias de foguetes/satélites, abre a **árvore tecnológica espacial** com frotas, colônias orbitais e maravilhas galácticas.

Limitação honesta dessa escolha: o mapa continua sendo o mapa normal do Unciv (continentes/oceanos), não um mapa literal de espaço com sistemas estelares. As naves clássicas usam os tipos navais/aéreos do jogo base (`Ranged Water`, `Melee Water`, `Fighter`, `Bomber`), então navegam pelo oceano e pelo ar; a expansão terrestre adicionou exército de terra e naves hover que andam sobre terra e água (ver seção própria). Um ruleset espacial completo com terrenos de espaço é o próximo passo possível (ver "Como expandir").

## Conteúdo

- **8 impérios jogáveis**, cada um com líder, bônus único, cores próprias e cidades com nomes de sistemas/planetas:
  - **Império da Humanidade** (Imperatriz Helena Terranova) — bônus *Destino da Humanidade*: ciência das bibliotecas e construção mais rápida de naves; unidade única **Guardião da Humanidade** e construção única **Farol da Humanidade**.
  - **Federação Aurélia** — comércio e créditos.
  - **Domínio Kestravia** — militar; unidade única **Lança de Kestravia**.
  - **República Sylvaris** — crescimento e comida.
  - **Califado Qamar** — rotas comerciais; unidade única **Vela de Qamar**.
  - **Coletivo Nortânia** — produção; construção única **Forja Vost**.
  - **Enxame Vexal** — mente coletiva; unidade única **Mente Vexal**.
  - **Liga dos Portos Livres** — comércio marítimo/interestelar.
- **50 tecnologias espaciais** em 15 colunas novas da árvore depois da árvore do jogo base (Era Futura), entrando a partir de tecnologias do jogo base (*Rocketry* e *Satellites*). As 21 originais (Propulsão Orbital, Sensores Estelares, Colonização Orbital, Estaleiros Orbitais, Escudos Defletores, Mineração de Asteroides, Armas de Energia, Inteligência Artificial, Terraformação, Caças Estelares, Redes Neurais, Couraçados Espaciais, Fusão Antimatéria, Dobra Espacial, Império Galáctico e outras) ganharam uma **expansão focada em economia galáctica** com 16 tecnologias novas — Indústria Orbital Avançada, Logística Interestelar, Bancos Galácticos, Turismo Espacial, Mineração Profunda, Rotas de Dobra Comerciais, Crédito Galáctico, Corporações Interestelares, Energia de Fusão Comercial, Cadeias de Suprimento Galácticas, Mercado de Recursos, Administração de Colônias, Economia de Dados, Megaestruturas Econômicas, Padrão de Créditos Galácticos e Prosperidade Galáctica — mais a tecnologia de locomoção **Teleporte Quântico** (ver seção própria) e uma **expansão militar** com 8 tecnologias novas — Engenharia de Frotas, Armas de Destruição em Massa, Guerra Eletrônica, Defesa Planetária, Supercapitais, Singularidade Controlada, Enxames Autônomos e Matéria Estranha — que desbloqueiam as naves novas e as armas de destruição em massa (ver seção própria), e uma **expansão terrestre** com 4 tecnologias novas — Exoarmaduras e Mechs, Propulsão Antigravidade, Guerra Terrestre Orbital e Frotas Atmosféricas — que desbloqueiam o exército terrestre e as naves hover (ver seção própria). Cada uma desbloqueia construções/unidades de verdade.
- **50 unidades espaciais**: Sonda de Reconhecimento, Nave Colonizadora, Transporte Orbital, Corveta, Fragata, Caça Estelar, Cruzador, Encouraçado, **Supercruzador da Humanidade**, Porta-Naves Orbital, Nave de Suporte (cura adjacentes), Nave Furtiva (invisível a não-adjacentes), Bombardeiro Orbital, Destruidor de Asteroides, **Cargueiro Interestelar** (transporte econômico, carrega 3 unidades) e **Nave Mineradora** + 4 unidades únicas de império. A expansão militar adicionou 11 naves novas — **Interceptador Estelar** (intercepta ataques aéreos), **Drone de Combate** e **Enxame de Drones** (baratos, manutenção pela metade), **Destruidor Pesado**, **Cruzador de Batalha**, **Encouraçado de Nova Geração** (a capital genérica mais forte), **Nave-Mãe Orbital** (carrega 5 caças e repara adjacentes), **Nave de Cerco Orbital** (bônus contra cidades, fogo indireto), **Nave de Guerra Eletrônica** (intercepta e enxerga submarinos/furtivas), **Nave de Reparo Avançada** (cura 20 HP dos adjacentes) e **Nave Furtiva Avançada** (invisível, bônus de ataque) — e 4 **armas de destruição em massa** (ver seção própria), mais **9 unidades terrestres** e **6 naves hover** da expansão terrestre (ver seção própria). Custos/força/movimento/alcance progressivos por era, com cadeia de upgrades (Sonda → Caça, Corveta → Fragata → Cruzador → Encouraçado → Supercruzador).
- **46 construções**: Porto Espacial, Observatório Estelar, Cúpula Colonial, Estaleiro Orbital, Gerador de Escudos (defesa da cidade), Refinaria de Asteroides, Laboratório de Energia, Núcleo de IA, Jardins Terraformados, Hangar de Caças, Rede Neural Planetária, Arcologia Orbital, Docas de Couraçados, Reator de Antimatéria, Embaixada Galáctica, Portal de Dobra, as econômicas Fábrica Orbital, Centro de Logística, Banco Galáctico, Resort Orbital, Complexo de Mineração Profunda, Porto Franco Orbital (+25% de ouro das rotas comerciais), Bolsa de Valores Orbital, Sede Corporativa Interestelar, Usina de Fusão Comercial, Hub de Suprimento Galáctico (compras 15% mais baratas), Câmara de Comércio de Recursos, Ministério das Colônias, Centro de Dados Econômicos e **Portal de Teleporte**, maravilhas **Farol da Lua Eterno**, **Trono do Império Galáctico**, **Anel Orbital** e **Banco Central Galáctico**, maravilhas nacionais Academia de Almirantes, Sede Corporativa Interestelar, Capital Econômica Galáctica e **Arsenal de Antimatéria** (habilita as armas de destruição em massa), as defesas **Abrigo Planetário** e **Bateria Anti-Orbital**, 5 construções econômicas **cedo no jogo, exclusivas da dificuldade Sandbox** (Mercado de Créditos sem tecnologia, Casa de Crédito em Currency, Centro de Administração Colonial em Mathematics, Porto Comercial Livre em Compass e Observatório Econômico em Astronomy — ver seção Sandbox) + 2 construções únicas.
- **6 recursos espaciais**: Titânio Estelar, Cristais de Dobra, Hélio-3, Antimatéria (estratégicos — exigidos pelas naves pesadas), Especiarias Estelares (luxo) e Dados Antigos (bônus de ciência), usando melhorias do jogo base (Mina, Plataforma Offshore, Plantação, Posto Comercial (*Trading post*)).
- **Doutrina Estelar**: ramo de políticas espaciais (Exploração Profunda, Colonização Acelerada, Frotas Permanentes, Comércio Interestelar + finalizador).
- **5 promoções espaciais**: Motores de Dobra I, Escudos Reforçados, Artilharia de Precisão, Piloto Veterano e **Salto Quântico** (teleporte entre cidades, ver abaixo).
- **Dificuldade Sandbox** (`jsons/Difficulties.json`): modo livre para construir e testar sem pressão, bem mais fácil que a dificuldade mais fácil do jogo base. Ver a seção própria abaixo.

Nomes internos em português (sem acentos, para evitar problemas de codificação/referência entre arquivos); os textos de apresentação dos líderes também estão em português.

## Como instalar

### Android (celular)

Opção A — importar o ZIP pela tela de mods (recomendado):

1. Baixe o arquivo `Imperium-Galactic-Unciv-Mod.zip` para o celular.
2. Abra o Unciv e, na tela principal, toque em **Mods**.
3. Use a opção de baixar/importar mod a partir de arquivo/URL conforme a sua versão do jogo mostrar (o Unciv aceita ZIP de mod com uma única pasta dentro — este ZIP já vem nesse formato).
4. Se a sua versão não mostrar importação de arquivo local, use a Opção B.

Opção B — copiar a pasta manualmente:

1. Extraia o ZIP; você terá a pasta `Imperium-Galactic-Unciv-Mod`.
2. Copie essa pasta para `Android/data/com.unciv.app/files/mods/` no armazenamento do celular (crie a pasta `mods` se não existir).
3. Abra o Unciv: na inicialização ele copia os mods dessa pasta para o armazenamento interno do jogo.
4. Confira em **Mods** na tela principal se o mod aparece na lista.

### PC (desktop)

1. Extraia o ZIP.
2. Copie a pasta `Imperium-Galactic-Unciv-Mod` para a pasta `mods/` que fica ao lado do arquivo `.jar` do Unciv (crie a pasta `mods` se não existir).
3. Abra o jogo e confira em **Mods** na tela principal.

### Ativar numa partida nova

1. Na tela principal, inicie um **novo jogo**.
2. Na configuração da partida, na seção de mods/ruleset, ative **Imperium Galactic** (nome exibido a partir da pasta do mod) junto do ruleset base.
3. Escolha seu império — por exemplo, o **Império da Humanidade** — e os adversários.
4. Jogue normalmente até pesquisar *Rocketry* e *Satellites*: a partir daí as tecnologias espaciais aparecem na árvore e liberam portos espaciais, frotas e colônias orbitais.

> Dica: para ver o conteúdo espacial mais rápido, comece numa era mais avançada nas opções da partida, se a sua versão permitir.

## Exército terrestre e naves hover — guerra na terra

As naves clássicas do mod são navais/aéreas: não andam sobre a terra. Esta expansão resolve isso dos dois jeitos, sem converter as naves antigas (o papel naval continua igual):

### Exército terrestre espacial (9 unidades, andam na terra e conquistam cidades)

| Unidade | Tipo | Tecnologia | Papel |
|---|---|---|---|
| **Veículo de Reconhecimento Hover** | Scout | Sensores Estelares | Rápido (6 de movimento), ignora custo de terreno e enxerga +2 |
| **Fuzileiros Espaciais** | Gunpowder | Armas de Energia | Infantaria de linha; melhora para a Infantaria de Armadura Orbital |
| **Infantaria de Armadura Orbital** | Gunpowder | Exoarmaduras e Mechs | Infantaria pesada, +25% de força defendendo |
| **Tanque de Plasma** | Armored | Blindagem Composta | Blindado rápido, ataca e continua andando; melhora para o Mech de Assalto |
| **Mech de Assalto** | Armored | Exoarmaduras e Mechs | Mech de frente; melhora para o Mech Titã |
| **Mech Titã** | Armored | Guerra Terrestre Orbital | Gigante caro e lento, +33% de força contra cidades |
| **Artilharia Orbital Móvel** | Siege | Couraçados Espaciais | Alcance 3, fogo indireto e +200% contra cidades — bombardeia, **não conquista** cidade |
| **Antiaérea Móvel** | Gunpowder | Guerra Eletrônica | Intercepta 100% dos ataques aéreos, bônus contra aeronaves e helicópteros |
| **Engenheiro de Combate** | Gunpowder | Logística Orbital | Cura +15 HP das unidades adjacentes e saqueia sem custo de movimento |

Todas são genéricas (os 8 impérios podem construir) e usam os tipos terrestres reais do jogo base, então recebem as promoções terrestres normais (Shock, Drill, Blitz, March etc.) mais as promoções do mod.

### Naves hover/antigravidade (6 unidades, voam sobre terra E água)

São unidades de tipo terrestre (`Armored`) com o *unique* oficial do Unciv **"May travel on Water tiles without embarking"** (viajar sobre a água sem embarcar), mais "All tiles cost 1 movement" (todo hexágono custa 1 de movimento) e "Ignores Zone of Control" (ignora zona de controle). Resultado: elas flutuam sobre o mapa inteiro — terra, costa e oceano — sem embarcar.

| Unidade | Tecnologia | Conquista cidade? | Papel |
|---|---|---|---|
| **Corveta Hover** | Propulsão Antigravidade | **Sim** (corpo a corpo) | Hover de linha; melhora para o Destruidor Hover |
| **Destruidor Hover** | Frotas Atmosféricas | **Sim** (corpo a corpo) | Rápido (7 de movimento), +50% de força atacando |
| **Fragata Antigravidade** | Propulsão Antigravidade | Não — bombardeia (alcance 2) | Fogo de apoio; melhora para o Cruzador Atmosférico |
| **Cruzador Atmosférico** | Frotas Atmosféricas | Não — bombardeia (alcance 3) | Fogo de apoio pesado; melhora para o Encouraçado Atmosférico |
| **Encouraçado Atmosférico** | Frotas Atmosféricas | Não — bombardeia (alcance 3) | O maior bombardeiro hover, +33% contra cidades |
| **Nave de Transporte Hover** | Propulsão Antigravidade | **Sim** (corpo a corpo) | Carrega até 3 unidades e leva a tropa por cima de terra e mar |

Regra simples: hover **sem alcance** (corpo a corpo) conquista cidade; hover **com alcance** só bombardeia — leve uma unidade corpo a corpo junto para tomar a cidade. As promoções do mod (Motores de Dobra I, Escudos Reforçados, Artilharia de Precisão e Salto Quântico) também valem para as unidades terrestres e hover.

Como testar: atualize o mod, crie partida nova (era avançada ajuda), pesquise até **Propulsão Antigravidade** (depois de Dobra Espacial + Logística Interestelar), construa uma Corveta Hover numa cidade do interior, mande ela andar pela terra até a costa e entrar no mar sem embarcar, e depois atacar uma cidade inimiga para conquistar. Se ela travar na costa ou não conquistar, mande print.

## Teleporte Quântico — teleporte entre cidades

A tecnologia **Teleporte Quântico** (depois de Dobra Espacial + Logística Interestelar) desbloqueia a construção **Portal de Teleporte** (exige Portal de Dobra na cidade; custo alto e manutenção de 6, porque é poderosa).

Como funciona de verdade no jogo: o Unciv não tem um botão de "teleportar qualquer unidade" nem aeroporto estilo Civilization; a mecânica real que ele suporta é o **salto (paradrop)** — a mesma do Grande Almirante de trocar de porto. O mod usa essa mecânica assim:

1. Construa o **Portal de Teleporte** nas cidades entre as quais quer teleportar (as duas pontas).
2. Unidades **treinadas numa cidade com portal** já nascem com a promoção **Salto Quântico**. Unidades antigas podem escolher essa promoção ao subir de nível (depois de Motores de Dobra I).
3. Com a unidade **no centro de uma cidade sua**, use a ação de salto/teleporte dela e escolha o centro de outra cidade costeira sua a até **30 hexágonos** de distância: ela aparece lá instantaneamente, no mesmo turno.

Limitações honestas: só funciona de cidade para cidade (não para qualquer hexágono), a cidade de destino precisa ser costeira (limitação da mecânica de salto do jogo base, e as naves são unidades aquáticas/aéreas), alcance máximo de 30 hexágonos, e unidades já existentes só teleportam depois de ganhar a promoção ao subir de nível.

## Armas de destruição em massa

Quatro armas usando a **mecânica nuclear real do Unciv** (a mesma da Bomba Atômica e do Míssil Nuclear do jogo base): explodem em área ao atacar, destroem-se no ataque, devastam população, guarnição, unidades e melhorias ao redor do alvo e deixam o terreno atingido em ruínas. Não é um efeito inventado — é o modelo nuclear do jogo, com identidade espacial.

Para construir qualquer uma delas, primeiro é preciso erguer a maravilha nacional **Arsenal de Antimatéria** (tecnologia Armas de Destruição em Massa; custo 2.500, manutenção 8, alerta global ao concluir, não pode ser apressada com ouro) — igual ao Projeto Manhattan do jogo base. Sem o arsenal, as armas não aparecem para produção.

| Arma | Tecnologia | Alcance | Força da explosão | Raio | Custo | Recursos consumidos |
|---|---|---|---|---|---|---|
| **Torpedo de Antimatéria** | Armas de Destruição em Massa | 10 | 1 (como a Bomba Atômica) | 2 | 2.000 | 1 Antimatéria |
| **Bomba de Fusão Orbital** | Armas de Destruição em Massa | 12 | 2 (como o Míssil Nuclear) | 2 | 3.000 | 2 Antimatéria |
| **Míssil de Singularidade** | Singularidade Controlada | 16 | 3 | 3 | 4.500 | 2 Antimatéria + 1 Cristal de Dobra |
| **Arma de Matéria Estranha** | Matéria Estranha | 20 | 4 | 3 | 7.500 | 3 Antimatéria + 2 Cristais de Dobra |

Notas honestas:

- Os recursos são **consumidos** ao construir (como o Urânio do Míssil Nuclear), então cada arma compete com suas naves pesadas pela Antimatéria e pelos Cristais de Dobra. Mesmo na Sandbox (custos a 10%), a Arma de Matéria Estranha continua cara e rara — é de propósito, para não virar spam.
- A Bomba de Fusão Orbital é uma aeronave (como a Bomba Atômica): fica baseada numa cidade ou porta-naves e pode ser interceptada no caminho. Os mísseis/torpedo não podem ser interceptados, como no jogo base.
- **Defesa:** a tecnologia Defesa Planetária desbloqueia o **Abrigo Planetário** (perda de população e dano à guarnição por ataques nucleares reduzidos em 75% na cidade, mesma mecânica do Abrigo Antiaéreo/Bomb Shelter do jogo base) e a **Bateria Anti-Orbital** (força e vida extras para a cidade). Construa abrigo nas cidades importantes antes de provocar quem tem arsenal.
- Se a sua partida estiver com a opção de armas nucleares desligada nas configurações, o efeito pode mudar conforme a versão do jogo — teste na sua versão e avise se algo se comportar diferente.


## Dificuldade Sandbox

Para jogar livre, construir seu império e testar as naves sem pressão, escolha a dificuldade **Sandbox** ao criar a partida nova (no seletor de dificuldade da tela de novo jogo, junto de Settler, Chieftain, Prince etc. — ela só aparece com este mod ativado). Ela só entra em partida nova, não em partida já começada.

### O que ela faz, em linguagem simples (com números)

Antes, a Sandbox só tinha descontos e IA fraca — bônus que quase não se veem na tela. Agora ela também dá recursos **visíveis, todo turno, só para você** (jogador humano; a IA não recebe):

- **Renda por cidade, todo turno**: cada cidade sua ganha **+20 de ouro, +10 de ciência, +10 de cultura, +5 de fé, +5 de produção e +5 de comida** por turno, automaticamente.
- **Bônus percentual em todas as suas cidades**: **+100% de ouro** (o ouro da cidade dobra), **+50% de ciência, +50% de produção e +50% de cultura**.
- **Mesada no começo de cada turno**: **+50 de ouro, +20 de ciência e +20 de cultura** direto para você, todo turno. É para você ver o tesouro subir já nos primeiros turnos.
- **Tudo bem mais barato para você**: pesquisa, unidades, construções e políticas custam **10% do preço normal** (antes era 25%).
- **Felicidade de sobra**: 50 de felicidade base, +3 por recurso de luxo e infelicidade reduzida a 10% do normal.
- **Exército grande sem sufoco**: limite de suprimento de unidades de 50 + 10 por cidade.
- **Começo turbinado**: você já começa com 1 Colonizador (Settler), 2 Trabalhadores (Worker) e 1 Batedor (Scout) extras.
- **IA bem enfraquecida**: cidades da IA crescem 3× mais devagar, unidades/construções/maravilhas dela custam 3× mais, manutenção 2× mais cara, infelicidade dela dobrada, sem tecnologias grátis, sem unidades iniciais extras e sem troca de tecnologias entre IAs.
- **Bárbaros quase inofensivos**: você tem +200% de força contra eles, eles demoram 30 turnos a mais para começar a aparecer, não entram no seu território e limpar um acampamento rende 200 de ouro (créditos).

### Construções que dão ouro logo no começo (só na Sandbox)

As construções econômicas grandes do mod (Banco Galáctico, Bolsa de Valores Orbital etc.) ficam no fim da árvore tecnológica espacial, então demoravam demais para aparecer. Por isso a Sandbox ganhou 5 construções econômicas **cedo no jogo**, baratas, sem manutenção, que **só aparecem na dificuldade Sandbox e só para o jogador humano** (não quebram as dificuldades normais):

| Construção | Quando libera | O que dá |
|---|---|---|
| **Mercado de Créditos** | Desde o começo, sem tecnologia | +8 ouro/turno, +25% de ouro na cidade, +1 felicidade, 1 vaga de Mercador |
| **Casa de Crédito** | Tecnologia *Currency* | +12 ouro/turno, +50% de ouro na cidade, 2 vagas de Mercador |
| **Centro de Administração Colonial** | Tecnologia *Mathematics* | +6 ouro, +4 cultura, +4 felicidade, +4 produção por turno |
| **Porto Comercial Livre** | Tecnologia *Compass* | +10 ouro, +3 produção por turno, +25% de ouro das rotas comerciais, conecta rotas pelo mar |
| **Observatório Econômico** | Tecnologia *Astronomy* | +8 ouro, +8 ciência, +5 produção por turno, +25% de ciência na cidade |

Onde encontrar: na tela da cidade, na lista de construções para produzir — o Mercado de Créditos já aparece na primeira cidade, sem pesquisar nada. Com os custos da Sandbox a 10%, cada uma fica pronta em poucos turnos.

### Como sentir a diferença no jogo

1. Atualize o mod (abaixo) e crie uma **partida nova** na dificuldade **Sandbox**.
2. Funde a primeira cidade e olhe o topo da tela: o ouro por turno já nasce alto (+20 da cidade, dobrado pelo +100%, mais a mesada de +50 por turno).
3. Na primeira cidade, produza o **Mercado de Créditos** — ele não pede tecnologia nenhuma.
4. Pesquise *Currency* (baratinha na Sandbox) e construa a **Casa de Crédito** para o ouro disparar de vez.

### Como atualizar o mod (para receber a Sandbox e futuras novidades)

Se você instalou pelo GitHub, não precisa baixar ZIP nem mexer em pasta:

1. Abra o Unciv e toque em **Mods** na tela principal.
2. Se aparecer opção de atualizar o mod Imperium Galactic, use ela. Se não aparecer, baixe de novo em **Download mod from URL** colando o mesmo endereço: `https://github.com/Ddraig-god/Imperium-Galactic-Unciv-Mod`
3. Crie uma **partida nova** com o mod ativado e escolha a dificuldade **Sandbox** — dificuldades novas não entram em partidas já começadas.

## Compatibilidade

- Feito para o ruleset base atual do Unciv (referencia tecnologias, tipos de unidade, terrenos e melhorias do jogo base pelos nomes oficiais).
- Por ser extensão, combina com o jogo base sem substituir nada; outros mods de extensão podem coexistir, mas mods que alteram as mesmas tecnologias/unidades podem conflitar.
- Não inclui imagens/ícones próprios: o mod é só JSON + este README, para carregar limpo também no Android (ícones de mod exigem atlas de texturas gerado na versão desktop). As unidades usam os ícones padrão do jogo.

## O que foi testado

- **Validação estrutural com script Python**: sintaxe de todos os JSONs e referências cruzadas conferidas — pré-requisitos de tecnologias existem, unidades únicas apontam para nações existentes, construções referenciam tecnologias/construções existentes, recursos exigidos existem, cadeia de upgrades válida, cores RGB válidas, ramo de políticas com finalizador no formato exigido. Resultado: **OK** (8 nações, 50 tecnologias, 50 unidades, 46 construções, 6 recursos, 1 ramo de políticas, 5 promoções).
- Formato dos arquivos conferido na documentação oficial de modding do Unciv (estrutura `jsons/`, `ModOptions.json`, nomes de arquivos e campos, tipos de unidade atuais `Ranged Water`/`Melee Water`/`Fighter`/`Bomber`) e *uniques* apenas de modelos documentados do jogo base.
- **Não foi testado dentro do jogo** (sem Unciv executável neste ambiente de criação): o carregamento real na sua versão e o balanceamento fino só se confirmam jogando. Se algo não aparecer ou der erro ao ativar, anote a mensagem e a versão do Unciv para corrigirmos.

## Limitações honestas

- Mapa e terrenos são os do jogo base (sem terreno "espaço"); as naves clássicas navegam como unidades navais/aéreas e só as naves hover andam sobre terra e água.
- A Nave Colonizadora é uma nave de transporte/colônia temática; fundar cidades continua sendo função do Colonizador (Settler) do jogo base.
- Sem ícones/arte próprios nesta versão (ver Compatibilidade).
- Personalidade de IA detalhada não foi incluída: a documentação indica que o sistema de personalidades ainda não está completo e pode quebrar mods; os impérios usam apenas a preferência de vitória documentada.
- Balanceamento é simples e progressivo, mas não foi jogado por uma pessoa ainda.

## Como editar e expandir

Todos os arquivos ficam em `jsons/` e são JSON editável em qualquer editor de texto:

- `Nations.json` — impérios, líderes, bônus, cores e cidades.
- `Techs.json` — colunas/tecnologias espaciais (colunas 18–32, depois da árvore base, sem colidir com tecnologias do jogo base; colunas 24–27 são a expansão econômica + Teleporte Quântico, colunas 28–30 são a expansão militar e as armas de destruição em massa, colunas 31–32 são a expansão terrestre/hover).
- `Units.json` — naves, exército terrestre e naves hover (custo, força, movimento, alcance, `uniqueTo`, `replaces`, `upgradesTo`).
- `Buildings.json` — construções e maravilhas.
- `TileResources.json` — recursos espaciais.
- `Policies.json` — Doutrina Estelar.
- `UnitPromotions.json` — promoções.
- `Difficulties.json` — dificuldade Sandbox (modificadores do jogador, da IA e dos bárbaros, mais os bônus por turno só para o jogador humano).
- `ModOptions.json` — opções do mod (`isBaseRuleset: false`).

Próximos passos possíveis: ícones próprios (gerar o atlas na versão desktop), mais impérios, eventos/religiões espaciais, e a versão **base ruleset** completa com terrenos de espaço, eras espaciais próprias e mapa galáctico — maior, mas arriscada, por isso ficou como evolução e não como primeira entrega.

Para publicar e baixar direto pela tela de mods: crie um repositório no GitHub com as pastas `jsons/` (e `Images/`, se houver) na raiz, adicione o tópico `unciv-mod` e baixe no jogo em **Mods → Download mod from URL** colando o endereço do repositório.


## Ícones

O mod tem 171 ícones originais desenhados por código (branco sobre fundo
transparente, 100×100, no padrão do Unciv), cobrindo 8 impérios, 50 unidades, 46 construções, 50 tecnologias, 6 recursos, 5 promoções e 6 políticas.
Eles ficam em `Images/` (NationIcons, UnitIcons, BuildingIcons, TechIcons,
ResourceIcons, UnitPromotionIcons e PolicyIcons) e empacotados no atlas
`game.png` + `game.atlas` na raiz, que é o que o jogo carrega no Android.
O script `tools/generate_icons.py` regenera tudo e o workflow do GitHub
`.github/workflows/generate-icons.yml` roda ele a cada atualização dos JSONs.
