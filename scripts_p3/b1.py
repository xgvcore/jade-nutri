import json
def S(tempo, fala, tela, enq, banco=""):
    return {"tempo": tempo, "fala": fala, "tela": tela, "enq": enq, "banco": banco}
def L(txt, visual):
    return {"txt": txt, "visual": visual}
BASE = "#nutricionistavegetariana #saudedamulher #nutricionistasalvador"

posts = [
{
 "d": "2027-02-08", "f": "P", "p": "vida", "h": "10:00",
 "t": "Bom Carnaval",
 "g": "Carnaval é festa. Cuidar de si também pode ser.",
 "obj": "Desejar bom Carnaval com leveza e lembrar cuidados simples, sem regras nem culpa.",
 "cen": "rua",
 "roupa": "blusa lisa amarela ou laranja, brinco colorido grande, cabelo solto",
 "slides": [
  L("Bom Carnaval! 🤎\nCurta do seu jeito. Cuidar de si também faz parte da festa.", "foto dela sorrindo na rua do Rio Vermelho com confete; ou Pexels: 'carnival confetti street Brazil' com texto por cima"),
  L("Story 1 (manhã): Antes de sair: coma uma refeição de verdade e encha a garrafinha.", "foto de prato simples (arroz, feijão, salada) + garrafa d'água; enquete 'Já comeu hoje?' Sim / Vou agora"),
  L("Story 2 (tarde): No meio da festa: água entre um copo e outro, frutas e lanches que você goste.", "Pixabay: 'water bottle summer'; figurinha de gota d'água"),
  L("Story 3 (noite): Voltou pra casa? Banho, água e cama. O corpo agradece o descanso. Na quarta a gente conversa sobre voltar bem — sem compensar nada.", "foto dela de pijama ou xícara de chá na mesa de cabeceira; caixinha 'Qual seu bloco favorito?'")
 ],
 "leg": "Bom Carnaval, gente! 🤎\nNão precisa escolher entre curtir e se cuidar.\nComer antes de sair, beber água ao longo do dia e descansar já ajudam muito.\nE se não der pra fazer tudo certinho? Tudo bem. Sem culpa.\nNa quarta tem conversa sobre voltar bem.",
 "tags": BASE + " #carnavalsalvador #autocuidado",
 "st": "Manhã: 'antes de sair' (refeição + garrafinha). Almoço: enquete 'Já comeu hoje?'. Noite: 'voltou? água, banho e cama' + caixinha sobre bloco favorito.",
 "ia": "No Canva, use o modelo de story com confete, troque só a frase e a foto; peça ao ChatGPT 3 versões curtas da legenda e escolha a mais com a sua cara."
},
{
 "d": "2027-02-10", "f": "R", "p": "rel", "h": "19:00",
 "t": "Quarta de cinzas sem compensação",
 "g": "Passou o Carnaval. Você não precisa compensar nada.",
 "obj": "Desconstruir a ideia de jejum ou treino de castigo depois da festa e propor uma volta gentil à rotina.",
 "cen": "casa",
 "roupa": "blusa lisa terracota, brinco pequeno dourado",
 "cenas": [
  S("0–4 s", "Passou o Carnaval. Você não precisa compensar nada.", "Não precisa compensar 🤎", "close, olhando para a câmera, tom calmo"),
  S("4–16 s", "É comum a gente acordar na quarta pensando em jejum, em treino dobrado, em cortar tudo. Mas comida não é dívida, e exercício não é castigo.", "Comida não é dívida.\nExercício não é castigo.", "plano médio, gesticulando com calma"),
  S("16–28 s", "Pular refeições pra compensar costuma dar mais fome depois, mais cansaço e aquela sensação de descontrole. Vira um ciclo.", "Restringir → mais fome → culpa", "plano médio; corte para B-roll de pessoa cansada no sofá", "Pexels: 'tired woman sofa morning' — cobrir de 20 a 26 s"),
  S("28–42 s", "O que ajuda de verdade: voltar às refeições no horário de sempre, beber água, dormir e se movimentar do jeito que for gostoso.", "Refeição no horário · água · sono · movimento leve", "plano médio; B-roll de prato simples e copo d'água", "Pixabay: 'glass of water kitchen' — cobrir de 32 a 38 s"),
  S("42–50 s", "Você não saiu da linha. Você viveu uma festa. A rotina continua daqui.", "Você viveu uma festa.\nA rotina continua.", "close, sorriso leve")
 ],
 "leg": "Quarta-feira de cinzas não é dia de pagar penitência com o prato. 🤎\nJejum ou treino de castigo costumam piorar a relação com a comida.\nVolte devagar: refeições no horário, água, sono e movimento que dê prazer.\nVocê não saiu da linha. Viveu uma festa.",
 "tags": BASE + " #semculpa #comportamentoalimentar",
 "st": "Manhã: 'Como você acordou hoje?' (enquete: descansada / moída). Almoço: foto do almoço simples dela. Noite: repost do Reels + 'sem compensar, só voltar'.",
 "ia": "No CapCut, use 'Legendas automáticas' e depois ajuste a fonte para branca discreta; corte os silêncios com 'Remover pausas'."
},
{
 "d": "2027-02-11", "f": "C", "p": "nutri", "h": "12:00",
 "t": "Pós-Carnaval: o que ajuda o corpo a voltar",
 "g": "O corpo sabe voltar. Dá pra dar uma ajudinha.",
 "obj": "Mostrar 4 cuidados simples e baseados em evidência para retomar a rotina após o Carnaval.",
 "cen": "mesa",
 "roupa": "camisa de linho bege, brinco de argola",
 "slides": [
  L("Pós-Carnaval: o que ajuda o corpo a voltar 🍀", "foto dela na mesa posta com frutas e garrafa d'água, luz de janela"),
  L("Primeiro: o corpo sabe se reorganizar. Não precisa de detox, chá milagroso nem dieta restritiva.", "fundo liso areia, texto grande"),
  L("1. Sono\nDormir bem nas próximas noites é um dos cuidados mais importantes. Tente voltar aos horários de sempre.", "Pexels: 'bed morning light'"),
  L("2. Água\nCalor, festa e álcool aumentam a perda de líquidos. Tenha uma garrafinha por perto e beba ao longo do dia.", "foto de garrafa d'água e copo com limão na mesa"),
  L("3. Refeições regulares\nVoltar a comer em horários parecidos ajuda a fome e a saciedade a se ajustarem.", "ilustração simples de relógio com café, almoço e jantar"),
  L("4. Comida de verdade\nArroz, feijão, legumes, frutas, ovos. O básico bem feito já é muito.", "foto de prato baiano simples: arroz, feijão, abóbora, couve"),
  L("E o movimento? Uma caminhada leve já ajuda. Sem treino de castigo.", "Pexels: 'woman walking beach morning'"),
  L("Salve para os próximos dias e mande para quem está voltando da folia. 🤎", "foto dela sorrindo, segurando caneca")
 ],
 "leg": "O corpo sabe voltar, e dá pra ajudar com o básico. 🍀\nSono, água, refeições regulares e comida de verdade.\nNada de detox milagroso ou dieta restritiva.\nQual desses está mais difícil pra você agora?",
 "tags": BASE + " #poscarnaval #comidadeverdade",
 "st": "Manhã: 'Qual cuidado você vai escolher hoje?' (enquete sono / água). Almoço: prato dela. Noite: caixinha de perguntas sobre retomar a rotina.",
 "ia": "No Canva, crie o slide 3 e duplique para os slides 4–6 mudando só o número, o texto e a foto; mantém tudo padronizado em minutos."
},
{
 "d": "2027-02-13", "f": "R", "p": "comida", "h": "18:00",
 "t": "Detox não existe",
 "g": "Seu corpo já tem um sistema de detox. Dois, na verdade.",
 "obj": "Explicar que fígado e rins fazem a 'desintoxicação' e que suco verde pode ser gostoso, mas não é milagroso.",
 "cen": "cozinha",
 "roupa": "blusa lisa verde-oliva, avental de linho, cabelo preso",
 "cenas": [
  S("0–4 s", "Seu corpo já tem um sistema de detox. Dois, na verdade.", "Detox? Seu corpo já faz.", "close dela na bancada, copo de suco verde ao lado"),
  S("4–16 s", "O fígado e os rins trabalham o dia inteiro para transformar e eliminar o que o corpo não precisa. Nenhum suco faz esse trabalho por eles.", "Fígado + rins = detox de verdade", "plano médio; B-roll de ilustração do corpo", "Pixabay: 'liver kidney illustration' — cobrir de 6 a 14 s"),
  S("16–30 s", "Não existe estudo de qualidade mostrando que dietas ou chás 'detox' limpam o organismo. E algumas dessas dietas são tão restritivas que deixam a pessoa com fome e fraca.", "Sem evidência de 'limpeza'", "plano médio, tom calmo"),
  S("30–44 s", "Agora, o suco verde pode ser gostoso, sim! Couve, limão, hortelã, abacaxi. É uma forma de comer folha e fruta. Só não é remédio.", "Gostoso? Sim. Milagroso? Não.", "câmera de cima: ela batendo couve, abacaxi, limão e hortelã no liquidificador", "Pexels: 'green juice blender' — cobrir de 34 a 40 s se precisar"),
  S("44–56 s", "Quer ajudar fígado e rins? Beba água, durma, coma fibras, frutas e legumes, e pegue leve no álcool. Simples assim.", "Água · sono · fibras · menos álcool", "close, ela dá um gole no suco e sorri")
 ],
 "leg": "\"Detox\" é marketing. Quem faz a desintoxicação é o seu fígado e os seus rins, todo dia. 🍀\nSuco verde pode ser gostoso e uma forma de comer mais folhas e frutas.\nSó não é milagre, nem substitui comida.\nReceita do vídeo: couve, abacaxi, limão, hortelã e água.",
 "tags": BASE + " #detox #sucoverde",
 "st": "Manhã: quiz 'Detox limpa o fígado?' (sim / não). Almoço: receita do suco em foto. Noite: resposta do quiz + repost do Reels.",
 "ia": "No CapCut, use 'Recorte automático' para tirar o fundo do B-roll da ilustração e sobrepor ao lado dela enquanto fala."
},
{
 "d": "2027-02-15", "f": "C", "p": "ciclo", "h": "12:00",
 "t": "A semana antes da menstruação",
 "g": "Mais fome antes da menstruação? Isso tem explicação.",
 "obj": "Orientar o que pode ajudar na fase pré-menstrual sem listas de proibidos.",
 "cen": "mesa",
 "roupa": "vestido liso vinho, brinco pequeno",
 "slides": [
  L("A semana antes da menstruação: o que comer (sem proibições) 🤎", "foto dela na mesa posta com chá, frutas e castanhas"),
  L("Mais fome, vontade de doce, inchaço, mudanças de humor... Muitas mulheres sentem isso. As oscilações hormonais da fase lútea podem influenciar o apetite.", "fundo liso rosa-terra, texto"),
  L("1. Não pule refeições\nFicar muitas horas sem comer pode aumentar a vontade de doce e a irritação.", "ilustração simples de prato e relógio"),
  L("2. Inclua fibras e proteína\nFeijão, lentilha, ovos, iogurte, aveia e frutas ajudam na saciedade.", "foto de bowl com iogurte, aveia e banana"),
  L("3. Cálcio e magnésio na rotina\nAlguns estudos sugerem que o cálcio pode ajudar em sintomas da TPM. Fontes: leite, iogurte, queijo, folhas verde-escuras, sementes e castanhas.", "Pexels: 'nuts seeds bowl'"),
  L("4. Inchaço? Olhe o sal e a água\nMenos ultraprocessados salgados e mais água podem ajudar a sensação de inchaço.", "foto de copo d'água com rodelas de laranja"),
  L("5. Vontade de doce é permitida\nUm chocolate, uma fruta com doce de leite... comer com atenção e sem culpa costuma satisfazer mais.", "foto de quadradinho de chocolate ao lado de morangos"),
  L("Sintomas muito intensos, que atrapalham sua vida, merecem avaliação com ginecologista e nutricionista.", "foto dela calma, olhando para a câmera"),
  L("Salve para a sua próxima semana pré-menstrual. 🍀", "foto da mesa posta")
 ],
 "leg": "Antes da menstruação, a fome pode mudar mesmo. E tudo bem. 🤎\nRefeições regulares, fibras, proteína, cálcio e água podem ajudar.\nVontade de doce não é falha: é sinal pra acolher com atenção.\nSintomas muito fortes merecem avaliação individual.",
 "tags": BASE + " #tpm #ciclomenstrual",
 "st": "Manhã: enquete 'Sente mais fome antes de menstruar?'. Almoço: lanche pré-menstrual dela (iogurte + fruta + castanha). Noite: caixinha 'Qual sintoma mais te incomoda?'.",
 "ia": "Peça ao ChatGPT para revisar os textos dos slides deixando cada um com até 30 palavras; no Canva, use a paleta rosa-terra e bege em todos."
},
{
 "d": "2027-02-16", "f": "R", "p": "nutri", "h": "19:00",
 "t": "Ferro: 3 combinações",
 "g": "Três combinações simples para aproveitar melhor o ferro.",
 "obj": "Ensinar a combinar ferro vegetal com vitamina C e afastar café/chá das refeições.",
 "cen": "cozinha",
 "roupa": "blusa lisa mostarda, brinco de argola pequena",
 "cenas": [
  S("0–4 s", "Três combinações simples para aproveitar melhor o ferro.", "Ferro: 3 combinações 🍀", "close na bancada, potinhos de feijão e laranja à frente"),
  S("4–14 s", "O ferro dos vegetais, como feijão, lentilha e folhas escuras, é absorvido em menor quantidade. Mas a vitamina C na mesma refeição ajuda bastante.", "Ferro vegetal + vitamina C", "plano médio, mostrando os potinhos"),
  S("14–26 s", "Primeira: feijão com laranja, acerola ou caju de sobremesa. Segunda: lentilha com tomate e pimentão. Terceira: couve refogada com limão espremido por cima.", "1. Feijão + laranja\n2. Lentilha + tomate e pimentão\n3. Couve + limão", "câmera de cima montando os três pratos"),
  S("26–38 s", "E um cuidado: café e chá preto ou mate têm compostos que atrapalham a absorção. Prefira tomar longe do almoço e do jantar, cerca de uma hora antes ou depois.", "Café e chá: longe das refeições", "plano médio; B-roll de xícara de café", "Pexels: 'coffee cup table' — cobrir de 28 a 33 s"),
  S("38–48 s", "Cansaço frequente pode ter várias causas. Se suspeita de falta de ferro, converse com seu médico antes de suplementar.", "Suspeita? Exame antes de suplemento.", "close, tom acolhedor")
 ],
 "leg": "Ferro vegetal + vitamina C = parceria boa. 🍀\nFeijão com laranja, lentilha com tomate, couve com limão.\nCafé e chá: melhor longe das refeições principais.\nSuplemento de ferro só com avaliação e exame.",
 "tags": BASE + " #ferro #anemia",
 "st": "Manhã: quiz 'Café logo depois do almoço atrapalha o ferro?'. Almoço: prato dela com feijão + suco de acerola. Noite: resposta do quiz.",
 "ia": "No CapCut, use 'Texto' > 'Lista' para os três itens aparecerem um a um no ritmo da fala; marque o tempo com a forma de onda do áudio."
},
{
 "d": "2027-02-17", "f": "C", "p": "comida", "h": "12:00",
 "t": "Feijão de todo dia: 5 jeitos",
 "g": "Cansou do feijão? Ele pode virar outra coisa.",
 "obj": "Dar 5 ideias vegetais e populares para variar o feijão sem perder a praticidade.",
 "cen": "mesa",
 "roupa": "blusa lisa laranja-queimado, brinco de madeira",
 "slides": [
  L("Feijão de todo dia: 5 jeitos diferentes 🤎", "foto dela na mesa posta com panela de feijão e potinhos"),
  L("Feijão é fonte de fibras, proteína vegetal, ferro e é barato. Vale manter na rotina, e dá pra variar.", "fundo liso marrom-claro, texto"),
  L("1. Tutu de feijão\nFeijão batido com farinha de mandioca, alho e cebola. Cheiro-verde por cima.", "foto de tutu em travessa de barro"),
  L("2. Salada de feijão-fradinho\nCom tomate, cebola roxa, coentro, limão e azeite. Fria e fresca para o calor.", "foto de salada de feijão-fradinho"),
  L("3. Hambúrguer de feijão\nFeijão amassado + aveia ou farinha de mandioca + temperos. Na frigideira.", "Pexels: 'bean burger'"),
  L("4. Caldinho de feijão\nBatido, com alho e cebola refogados. Coentro e pimenta a gosto.", "foto de caldinho em copinho"),
  L("5. Feijão no cuscuz\nUma concha de feijão com cuscuz e legumes vira almoço completo.", "foto de cuscuz com feijão e abóbora"),
  L("Dica: congele o feijão cozido em porções. Facilita a semana inteira.", "foto de potes no congelador"),
  L("Qual você vai testar primeiro? Me conta. 🍀", "foto dela segurando colher de pau")
 ],
 "leg": "Feijão é comida de verdade, barata e cheia de nutrientes. 🤎\nTutu, salada de fradinho, hambúrguer, caldinho ou no cuscuz.\nTudo vegetal e fácil de fazer.\nSalve e me conte qual vai testar.",
 "tags": BASE + " #feijao #receitavegetariana",
 "st": "Manhã: enquete 'Feijão todo dia: ama ou cansou?'. Almoço: ela montando o cuscuz com feijão. Noite: caixinha 'Qual receita quer em vídeo?'.",
 "ia": "Fotografe todos os pratos no mesmo dia, mesma luz de janela; no Canva, aplique o mesmo filtro em todas as fotos para o carrossel ficar coeso."
}
]
json.dump(posts, open("/home/claude/jade-sistema/data/posts-3.part1.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(posts))
