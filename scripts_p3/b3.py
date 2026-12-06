import json
def S(tempo, fala, tela, enq, banco=""):
    return {"tempo": tempo, "fala": fala, "tela": tela, "enq": enq, "banco": banco}
def L(txt, visual):
    return {"txt": txt, "visual": visual}
BASE = "#nutricionistavegetariana #saudedamulher #nutricionistasalvador"

posts = [
{
 "d": "2027-03-01", "f": "C", "p": "rel", "h": "12:00",
 "t": "Seu corpo não é um projeto",
 "g": "Mês da mulher. Seu corpo não é um projeto.",
 "obj": "Abrir o mês da mulher propondo uma alimentação sem comparação e sem cobrança estética.",
 "cen": "mesa",
 "roupa": "vestido liso terracota, brinco de argola dourada",
 "slides": [
  L("Mês da mulher. Seu corpo não é um projeto. 🤎", "foto dela na mesa posta com flores, olhando para a câmera"),
  L("Desde cedo, a gente aprende que o corpo precisa ser corrigido: menos aqui, mais ali, antes do verão, antes da festa.", "fundo liso terracota, texto"),
  L("E a comida vira ferramenta de cobrança. Conta, culpa, compensação.", "fundo liso, texto"),
  L("Comparar o seu prato com o da influenciadora não diz nada sobre você. Rotina, ciclo, genética, história e fome são diferentes.", "Pexels: 'woman scrolling phone couch'"),
  L("Alimentação é cuidado, cultura, prazer e encontro. Não é castigo, nem prova.", "foto de mesa com comida baiana e mãos servindo"),
  L("Uma pergunta para este mês:\nem vez de 'o que eu preciso cortar?', que tal 'o que eu posso incluir para me sentir melhor?'", "fundo liso areia, texto em destaque"),
  L("Cuidar da saúde é diferente de perseguir um corpo. E todo corpo merece cuidado.", "foto dela sorrindo, flores na mesa"),
  L("Mande para uma mulher que precisa ler isso hoje. 🍀", "foto da mesa posta com flores")
 ],
 "leg": "Março, mês da mulher. 🤎\nSeu corpo não é um projeto a ser corrigido.\nComparar pratos não diz nada sobre a sua saúde.\nEste mês, troque 'o que cortar?' por 'o que incluir?'.\nMande para uma mulher que precisa ler isso.",
 "tags": BASE + " #mesdamulher #imagemcorporal",
 "st": "Manhã: 'Março começou: um mês para cuidar sem cobrar'. Almoço: prato dela + 'o que eu incluí hoje'. Noite: caixinha 'O que você quer incluir este mês?'.",
 "ia": "No Canva, use tipografia grande e fundo liso nos slides de texto; peça ao ChatGPT para encurtar cada frase sem perder o tom acolhedor."
},
{
 "d": "2027-03-02", "f": "R", "p": "ciclo", "h": "19:00",
 "t": "Climatério: sinais e alimentação",
 "g": "Antes da menopausa, o corpo dá sinais. Você conhece?",
 "obj": "Explicar o climatério, seus sinais comuns e como a alimentação pode ajudar, com acompanhamento.",
 "cen": "casa",
 "roupa": "blusa lisa vinho, brinco discreto",
 "cenas": [
  S("0–4 s", "Antes da menopausa, o corpo dá sinais. Você conhece?", "Climatério: os sinais 🤎", "close, tom calmo"),
  S("4–16 s", "Climatério é a fase de transição até o fim da vida reprodutiva. A menopausa é a última menstruação, confirmada depois de doze meses sem menstruar.", "Climatério ≠ menopausa", "plano médio, gesticulando"),
  S("16–30 s", "Alguns sinais comuns: ciclos irregulares, ondas de calor, suor à noite, sono pior, mudanças de humor. Cada mulher vive de um jeito.", "Ciclo irregular · calorões · sono · humor", "plano médio; B-roll de mulher se abanando", "Pexels: 'woman hot flash fan' — cobrir de 20 a 27 s"),
  S("30–46 s", "A alimentação ajuda: proteína nas refeições para preservar músculo, cálcio e vitamina D para os ossos, e fibras para o intestino e o coração.", "Proteína · cálcio e vitamina D · fibras", "close; B-roll de prato com tofu, folhas e iogurte", "Pixabay: 'healthy plate tofu greens' — cobrir de 38 a 44 s"),
  S("46–58 s", "Alguns estudos sugerem que a soja pode ajudar um pouco nos calorões. E observe se álcool ou café pioram os seus sintomas.", "Soja: efeito modesto · observe gatilhos", "plano médio"),
  S("58–66 s", "E não passe por isso sozinha. Converse com sua ginecologista e procure acompanhamento.", "Acompanhamento faz diferença", "close, acolhedora")
 ],
 "leg": "Climatério é a transição até a menopausa, e costuma dar sinais. 🤎\nCiclos irregulares, calorões, sono pior e mudanças de humor são comuns.\nProteína, cálcio, vitamina D e fibras ajudam a cuidar do corpo nessa fase.\nConverse com sua ginecologista. Você não precisa passar por isso sozinha.",
 "tags": BASE + " #climaterio #menopausa",
 "st": "Manhã: enquete 'Você sabe a diferença entre climatério e menopausa?'. Almoço: prato dela com tofu e folhas. Noite: caixinha 'Qual sintoma do climatério te incomoda?'.",
 "ia": "No CapCut, destaque palavras-chave da legenda automática em cor terracota (selecione a palavra > cor) para facilitar a leitura."
},
{
 "d": "2027-03-03", "f": "C", "p": "nutri", "h": "12:00",
 "t": "Proteína ao longo do dia (40+)",
 "g": "Depois dos 40, a proteína merece atenção em todas as refeições.",
 "obj": "Mostrar por que e como distribuir proteína ao longo do dia para preservar massa muscular e força.",
 "cen": "mesa",
 "roupa": "camisa de linho verde-oliva, brinco de argola",
 "slides": [
  L("Proteína ao longo do dia para mulheres 40+ 🍀", "foto dela na mesa posta com ovos, feijão, iogurte e tofu"),
  L("Com o passar dos anos, a gente perde massa muscular naturalmente. Após os 40, e com as mudanças hormonais do climatério, isso merece mais cuidado.", "fundo liso verde-claro, texto"),
  L("Músculo não é só estética: é força, equilíbrio, autonomia e proteção contra quedas.", "Pexels: 'mature woman carrying groceries'"),
  L("O erro comum: pouca proteína no café da manhã e no lanche, e quase tudo concentrado no almoço ou jantar.", "ilustração de três pratos: dois quase sem proteína, um cheio"),
  L("Estudos sugerem que distribuir a proteína entre as refeições favorece a manutenção muscular. A quantidade ideal é individual.", "fundo liso, texto"),
  L("Café da manhã: ovos, iogurte, queijo, tofu mexido.\nAlmoço e jantar: feijão, lentilha, grão-de-bico, ovo, tofu.\nLanches: iogurte, amendoim, castanhas, homus.", "foto de cada refeição em grade"),
  L("E o parceiro indispensável: exercício de força. Proteína sem estímulo muscular não faz o trabalho sozinha.", "Pexels: 'woman lifting dumbbells home'"),
  L("Tem doença renal ou outra condição de saúde? A quantidade de proteína precisa ser ajustada com acompanhamento.", "foto dela no consultório"),
  L("Salve e mande para uma mulher 40+ que você ama. 🤎", "foto da mesa posta")
 ],
 "leg": "Depois dos 40, proteína em todas as refeições faz diferença. 🍀\nOvos, iogurte, queijo, feijão, lentilha, grão-de-bico, tofu e amendoim.\nJunto com exercício de força, ajuda a preservar músculo, força e autonomia.\nA quantidade ideal é individual.",
 "tags": BASE + " #proteinavegetal #mulheres40mais",
 "st": "Manhã: café da manhã dela com ovo ou tofu. Almoço: enquete 'Seu café da manhã tem proteína?'. Noite: caixinha 'Dúvidas sobre proteína?'.",
 "ia": "No Canva, monte o slide 6 com 'Grade' de 3 fotos; peça ao ChatGPT ideias de lanches proteicos vegetarianos com ingredientes de feira."
},
{
 "d": "2027-03-04", "f": "R", "p": "comida", "h": "19:00",
 "t": "Lanches práticos para o trabalho",
 "g": "Lanche pro trabalho sem gastar muito nem perder tempo.",
 "obj": "Dar ideias de lanches práticos, baratos e saciantes para levar na bolsa.",
 "cen": "cozinha",
 "roupa": "blusa lisa coral, brinco pequeno, cabelo preso",
 "cenas": [
  S("0–4 s", "Lanche pro trabalho sem gastar muito nem perder tempo.", "Lanches para levar 🍀", "câmera de cima, potinhos e bolsa térmica na bancada"),
  S("4–14 s", "A dica é combinar: uma fruta ou carboidrato com uma proteína ou gordura boa. Assim sacia mais.", "Fruta + proteína/gordura boa", "plano médio dela na bancada"),
  S("14–26 s", "Banana com pasta de amendoim. Maçã com queijo. Iogurte com aveia e fruta picada.", "Banana + amendoim\nMaçã + queijo\nIogurte + aveia + fruta", "câmera de cima, montando os potinhos"),
  S("26–38 s", "Homus com palitos de cenoura e pepino. Pão integral com ovo cozido. E um mix de castanha com uva-passa.", "Homus + palitos\nPão + ovo\nCastanhas + passas", "câmera de cima, continuação"),
  S("38–48 s", "Dica de organização: separe as porções no domingo. Fruta lava e seca, castanha já em saquinho.", "Organize no domingo", "plano médio, ela guardando potinhos na geladeira"),
  S("48–55 s", "Lanche bom é o que você gosta e consegue levar. Qual vai pra sua bolsa amanhã?", "Qual vai pra sua bolsa?", "close, ela fecha a bolsa térmica e sorri")
 ],
 "leg": "Lanche prático: fruta ou carboidrato + proteína ou gordura boa. 🍀\nBanana com amendoim, maçã com queijo, iogurte com aveia, homus com palitos, pão com ovo, castanhas com passas.\nOrganize no domingo e a semana fica mais leve.\nQual vai pra sua bolsa amanhã?",
 "tags": BASE + " #lanchesaudavel #marmita",
 "st": "Manhã: foto da bolsa térmica dela. Almoço: enquete 'Você leva lanche ou compra na rua?'. Noite: lista dos 6 lanches em story para salvar.",
 "ia": "Grave tudo com a câmera fixa em cima (suporte de braço articulado) e use 'Transição de deslizar' do CapCut entre um lanche e outro."
},
{
 "d": "2027-03-06", "f": "R", "p": "vida", "h": "18:00",
 "t": "Por que eu escolhi a saúde da mulher",
 "g": "Deixa eu te contar por que escolhi cuidar de mulheres.",
 "obj": "Criar conexão contando a história pessoal da escolha do nicho, com espaços para ela completar.",
 "cen": "casa",
 "roupa": "blusa lisa cor de areia, brinco de argola dourada, cabelo solto",
 "cenas": [
  S("0–4 s", "Deixa eu te contar por que escolhi cuidar de mulheres.", "Por que saúde da mulher? 🤎", "close, luz da janela, tom de conversa"),
  S("4–18 s", "Tudo começou quando (complete: momento ou pessoa que despertou o interesse — ex.: uma experiência na família, uma aula, um estágio).", "(complete)", "plano médio, ela olha para o lado como quem lembra"),
  S("18–32 s", "Eu percebi que muitas mulheres aprendem a se relacionar com a comida pela falta: tirar, cortar, compensar. E isso pesa no corpo e na cabeça.", "Aprender pela falta pesa", "close"),
  S("32–46 s", "Na faculdade, (complete: o que você estudou ou viveu que confirmou a escolha — ex.: um projeto, uma professora, um atendimento no estágio).", "(complete)", "plano médio; B-roll de fotos da faculdade dela", "Fotos pessoais da faculdade; se não tiver, Pexels: 'university library books' — cobrir de 36 a 44 s"),
  S("46–58 s", "Ciclo, gestação, climatério... cada fase pede um cuidado diferente. E eu quero estar perto nessas fases, com escuta e sem cobrança.", "Cada fase, um cuidado", "close, sorriso leve"),
  S("58–66 s", "Pra mim, cuidar é incluir. (complete: uma frase sua de fechamento, do coração).", "Cuidar é incluir.", "close, olhando para a câmera")
 ],
 "leg": "Hoje é sobre mim, e sobre por que escolhi a saúde da mulher. 🤎\n(complete: uma ou duas frases suas sobre o início dessa história.)\nAcredito que cuidar é incluir, em cada fase da vida.\nE você, o que te trouxe até aqui?",
 "tags": BASE + " #nutricionista #minhahistoria",
 "st": "Manhã: foto antiga dela (complete: escolha uma foto da época da faculdade). Almoço: 'hoje sai um vídeo mais pessoal'. Noite: caixinha 'O que te trouxe até aqui?'.",
 "ia": "Escreva os trechos (complete) em tópicos e peça ao ChatGPT para deixar com cara de fala, sem mudar o sentido; grave em 2 ou 3 takes e escolha o mais natural."
},
{
 "d": "2027-03-08", "f": "C", "p": "ciclo", "h": "12:00",
 "t": "Um cuidado para cada fase da vida",
 "g": "Dia da Mulher: um cuidado de nutrição para cada fase.",
 "obj": "Celebrar o Dia Internacional da Mulher com um cuidado nutricional simples para cada fase da vida.",
 "cen": "mesa",
 "roupa": "vestido liso vinho ou lilás, brinco grande, flores na mesa",
 "slides": [
  L("Dia Internacional da Mulher: um cuidado de nutrição para cada fase da vida 🤎", "foto dela na mesa posta com flores e frutas"),
  L("Adolescência\nCálcio para os ossos em formação e ferro, que passa a ser perdido na menstruação.", "ilustração delicada de menina; ou Pixabay: 'teenage girl eating fruit'"),
  L("Vida adulta\nFerro, fibras e refeições regulares. Quem planeja engravidar deve conversar com o médico sobre ácido fólico antes da gestação.", "foto de prato com feijão, folhas e laranja"),
  L("Gestação e amamentação\nNecessidades mudam. Pré-natal e acompanhamento nutricional fazem toda a diferença.", "Pexels: 'pregnant woman healthy food'"),
  L("Climatério\nProteína, cálcio e vitamina D para músculos e ossos.", "foto de iogurte, tofu e folhas"),
  L("Envelhecimento\nProteína em todas as refeições, água ao longo do dia e atenção à vitamina B12.", "Pexels: 'elderly woman cooking'"),
  L("Em todas as fases: comer com prazer, sem culpa e com a comida da nossa cultura.", "foto de mesa baiana colorida"),
  L("Feliz Dia da Mulher. Hoje e todos os dias, cuidar é incluir. 🍀", "foto dela sorrindo com flores"),
  L("Marque uma mulher que você quer cuidar. 🤎", "foto da mesa com flores")
 ],
 "leg": "Feliz Dia Internacional da Mulher! 🤎\nCada fase pede um cuidado: cálcio na adolescência, ferro na vida adulta, pré-natal na gestação, proteína e cálcio no climatério, proteína e B12 no envelhecimento.\nEm todas: prazer, cultura e sem culpa.\nMarque uma mulher que você quer cuidar.",
 "tags": BASE + " #diadamulher #8demarco",
 "st": "Manhã: mensagem de Dia da Mulher com flores. Almoço: repost do carrossel. Noite: repost das marcações das seguidoras.",
 "ia": "No Canva, crie uma linha do tempo com 5 ícones (uma por fase) e use a mesma cor em todos os slides; o ChatGPT pode revisar a precisão de cada fase com fontes."
},
{
 "d": "2027-03-09", "f": "R", "p": "rel", "h": "19:00",
 "t": "Fome à noite",
 "g": "Chega a noite e bate uma fome enorme? Tem explicação.",
 "obj": "Mostrar causas comuns da fome noturna e ajustes do dia que ajudam, sem culpa.",
 "cen": "casa",
 "roupa": "blusa lisa azul-marinho, brinco pequeno",
 "cenas": [
  S("0–4 s", "Chega a noite e bate uma fome enorme? Tem explicação.", "Fome à noite? 🤎", "close, tom calmo"),
  S("4–16 s", "Muitas vezes, a fome da noite é a fome do dia que ficou guardada. Pulou o café, almoçou correndo, ficou sem lanche.", "Pular refeições cobra depois", "plano médio; B-roll de mulher trabalhando sem pausa", "Pexels: 'woman working laptop busy' — cobrir de 8 a 14 s"),
  S("16–28 s", "Outra causa: pouca proteína e pouca fibra durante o dia. São elas que ajudam a dar saciedade por mais tempo.", "Pouca proteína e fibra", "plano médio, gesticulando"),
  S("28–40 s", "E o cansaço. Dormir pouco e chegar exausta em casa pode aumentar a vontade de comer, principalmente coisas mais calóricas.", "Cansaço também dá fome", "close"),
  S("40–52 s", "O que ajuda: café da manhã e almoço de verdade, um lanche à tarde com proteína, e um jantar que você goste.", "Café + almoço + lanche + jantar", "plano médio; B-roll de lanche com iogurte e fruta", "Pixabay: 'yogurt fruit bowl' — cobrir de 44 a 50 s"),
  S("52–60 s", "Comer à noite não é erro. É um sinal. Escuta o que o seu dia está pedindo.", "Não é erro. É sinal.", "close, acolhedora")
 ],
 "leg": "Fome à noite costuma ser o dia cobrando a conta. 🤎\nPular refeições, pouca proteína e fibra, e cansaço são causas comuns.\nCafé da manhã, almoço de verdade e um lanche à tarde podem ajudar.\nComer à noite não é erro: é sinal.",
 "tags": BASE + " #fomeanoite #fomeemocional",
 "st": "Manhã: enquete 'Você toma café da manhã?'. Almoço: lanche da tarde dela pronto na bolsa. Noite: caixinha 'Em que horário sua fome aperta mais?'.",
 "ia": "No CapCut, use o filtro 'Noite quente' leve nas cenas e mantenha a legenda branca discreta; teste o gancho em 2 versões no Trial Reels do Instagram."
},
{
 "d": "2027-03-10", "f": "C", "p": "vida", "h": "12:00",
 "t": "3 meses por aqui",
 "g": "Três meses por aqui. Obrigada, e vem muita coisa.",
 "obj": "Celebrar 3 meses do perfil, contar o que vem a seguir e anunciar agendamentos abertos.",
 "cen": "consultorio",
 "roupa": "jaleco branco sobre blusa lisa terracota, brinco de argola dourada",
 "slides": [
  L("3 meses por aqui. Obrigada! 🤎", "foto dela sorrindo no consultório"),
  L("Quando comecei este perfil, queria falar de alimentação de um jeito leve, sem lista de proibidos e com a nossa comida.", "foto dela na mesa posta"),
  L("Nesses meses a gente conversou sobre ciclo, ferro, feijão, cuscuz, relação com a comida e muito mais.", "colagem de capas de posts anteriores"),
  L("O que vem agora:\n• mais receitas vegetais e baianas\n• conteúdo sobre cada fase da vida da mulher\n• mais respostas às suas dúvidas", "fundo liso areia, texto em lista"),
  L("Agendamentos abertos! 🍀\nPresencial: Centro Médico Alexander Fleming, Av. Anita Garibaldi, Salvador.", "foto da fachada ou da recepção do centro médico (sem pessoas identificáveis)"),
  L("Online: para quem está em qualquer lugar do Brasil.", "foto dela no notebook, em casa"),
  L("Na consulta: escuta, avaliação e um plano feito junto, no seu ritmo.", "detalhe da mesa do consultório"),
  L("Agende pelo link na bio. Te espero! 🤎", "foto dela acenando na porta do consultório")
 ],
 "leg": "Três meses por aqui, e muita gratidão por cada comentário e mensagem. 🤎\nVem mais receita vegetal e baiana, e conteúdo para cada fase da vida da mulher.\nAgendamentos abertos: presencial no Centro Médico Alexander Fleming (Av. Anita Garibaldi) e online.\nLink na bio.",
 "tags": BASE + " #nutricionistaonline #consultanutricional",
 "st": "Manhã: 'Hoje faz 3 meses de perfil!'. Almoço: caixinha 'Qual conteúdo você quer ver mais?'. Noite: story com link de agendamento e bastidor do consultório.",
 "ia": "No Canva, use 'Colagem' para o slide 3 com miniaturas das capas já publicadas; agende o post e os stories no Meta Business Suite."
}
]
json.dump(posts, open("/home/claude/jade-sistema/data/posts-3.part3.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(posts))
