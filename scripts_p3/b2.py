import json
def S(tempo, fala, tela, enq, banco=""):
    return {"tempo": tempo, "fala": fala, "tela": tela, "enq": enq, "banco": banco}
def L(txt, visual):
    return {"txt": txt, "visual": visual}
BASE = "#nutricionistavegetariana #saudedamulher #nutricionistasalvador"

posts = [
{
 "d": "2027-02-18", "f": "R", "p": "rel", "h": "19:00",
 "t": "Comer com atenção em 3 passos",
 "g": "Quando foi a última vez que você sentiu o gosto da comida?",
 "obj": "Ensinar 3 passos simples de comer com atenção, sem regras rígidas.",
 "cen": "mesa",
 "roupa": "blusa lisa verde-água, brinco pequeno",
 "cenas": [
  S("0–4 s", "Quando foi a última vez que você sentiu o gosto da comida?", "Você sente o gosto da comida?", "close dela na mesa posta, prato à frente"),
  S("4–14 s", "Na correria, a gente come olhando o celular, em pé, pensando no próximo compromisso. E aí termina o prato sem nem perceber.", "Celular · pressa · prato vazio", "plano médio; B-roll de pessoa comendo olhando o celular", "Pexels: 'woman eating looking at phone' — cobrir de 6 a 12 s"),
  S("14–26 s", "Passo um: antes de começar, pare por alguns segundos. Respire e perceba: quanta fome eu tenho agora?", "1. Pare e perceba a fome", "close, ela respira e olha para o prato"),
  S("26–38 s", "Passo dois: nas primeiras garfadas, preste atenção no sabor, na textura, no cheiro. Não precisa ser a refeição toda. Comece pelas primeiras.", "2. Sinta as primeiras garfadas", "detalhe da garfada e da mão; depois volta ao rosto"),
  S("38–50 s", "Passo três: no meio do prato, faça uma pausa. Pouse o talher e pergunte: ainda estou com fome, ou já estou satisfeita?", "3. Pausa no meio do prato", "plano médio, ela pousa o garfo"),
  S("50–58 s", "Não é regra, nem prova. É um jeito de voltar a escutar o seu corpo.", "Não é regra. É escuta. 🤎", "close, sorriso")
 ],
 "leg": "Comer com atenção não é comer devagar à força, nem seguir regra. 🤎\n1. Pare e perceba a fome.\n2. Sinta as primeiras garfadas.\n3. Faça uma pausa no meio do prato.\nTesta na próxima refeição e me conta.",
 "tags": BASE + " #comercomatencao #mindfuleating",
 "st": "Manhã: 'Desafio do dia: 3 passos em uma refeição'. Almoço: foto do prato dela sem celular na mesa. Noite: caixinha 'Como foi o teste?'.",
 "ia": "No CapCut, use 'Velocidade' > 'Curva' para deixar a garfada em câmera lenta no passo 2; dá a sensação de atenção."
},
{
 "d": "2027-02-20", "f": "R", "p": "vida", "h": "18:00",
 "t": "Bastidores do consultório",
 "g": "Vem conhecer onde a consulta acontece.",
 "obj": "Mostrar o consultório e como é a consulta, gerando proximidade sem expor pacientes.",
 "cen": "consultorio",
 "roupa": "jaleco branco sobre blusa lisa cor de areia, brinco pequeno",
 "cenas": [
  S("0–4 s", "Vem conhecer onde a consulta acontece.", "Bastidores do consultório 🍀", "ela abrindo a porta do consultório, câmera na mão atrás dela"),
  S("4–16 s", "Aqui é o meu cantinho no Centro Médico Alexander Fleming, na Anita Garibaldi. Cada detalhe foi pensado pra você se sentir à vontade.", "Centro Médico Alexander Fleming · Av. Anita Garibaldi", "plano aberto da sala; detalhes de planta, mesa e cadeiras"),
  S("16–28 s", "A consulta começa com conversa. Quero saber da sua rotina, do seu ciclo, do que você gosta de comer, do que te preocupa.", "Primeiro: conversa", "close dela sentada à mesa, caderno e caneta"),
  S("28–40 s", "Depois, avaliação: medidas, exames que você trouxer e o seu histórico. Tudo com calma e com o seu consentimento.", "Avaliação com calma", "detalhe da balança, fita métrica e bioimpedância (sem pessoa)"),
  S("40–52 s", "E o plano é construído junto. Nada de lista de proibidos. A gente começa incluindo, no seu ritmo.", "Plano feito junto. Incluir antes de cortar.", "close dela escrevendo; depois olhando para a câmera"),
  S("52–58 s", "Gostou? Se quiser marcar, o link está na bio.", "Agendamento: link na bio", "plano médio, ela acena na porta")
 ],
 "leg": "Um pouquinho dos bastidores do consultório. 🍀\nAqui a consulta começa com conversa e o plano é construído junto, no seu ritmo.\nCentro Médico Alexander Fleming, Av. Anita Garibaldi, Salvador.\nAtendo também online. Link na bio.",
 "tags": BASE + " #consultorionutricao #nutricionistaonline",
 "st": "Manhã: 'Hoje tem bastidor no feed'. Almoço: detalhe da plantinha da mesa. Noite: caixinha 'O que você quer saber sobre a primeira consulta?'.",
 "ia": "Grave os planos de detalhe em 4K e use o 'Zoom suave' do CapCut nos cortes; peça ao ChatGPT um roteiro de 3 perguntas frequentes para responder nos stories."
},
{
 "d": "2027-02-22", "f": "C", "p": "ciclo", "h": "12:00",
 "t": "Endometriose e alimentação",
 "g": "Endometriose e alimentação: o que a ciência sabe até agora.",
 "obj": "Informar com honestidade o que há de evidência (ainda limitada) e reforçar o acompanhamento médico.",
 "cen": "mesa",
 "roupa": "blusa lisa amarelo-mostarda, brinco discreto",
 "slides": [
  L("Endometriose e alimentação: o que a ciência sabe até agora 🤎", "foto dela na mesa posta, expressão calma"),
  L("A endometriose é uma condição crônica, em que um tecido parecido com o endométrio cresce fora do útero. Pode causar dor, cólicas fortes e dificuldade para engravidar.", "fundo liso amarelo-claro, texto"),
  L("Primeiro, com sinceridade: não existe dieta que cure endometriose. O tratamento é médico e individual.", "fundo liso, texto em destaque"),
  L("O que os estudos sugerem (evidência ainda limitada):\nPadrões alimentares com mais frutas, verduras, legumes, cereais integrais e leguminosas podem ajudar no bem-estar geral.", "foto de prato colorido com folhas, grão-de-bico e legumes"),
  L("Ômega-3 (sementes de linhaça e chia, nozes) aparece em alguns estudos ligado a menos inflamação, mas os resultados ainda não são conclusivos.", "Pexels: 'flax seeds chia walnuts'"),
  L("Dietas da internet (sem glúten, sem lactose, low FODMAP...) não servem para todas. Só fazem sentido com avaliação individual.", "fundo liso, ícone de ponto de interrogação"),
  L("Cortar grupos alimentares por conta própria pode trazer carências e mais sofrimento com a comida.", "fundo liso, texto"),
  L("O caminho: ginecologista para diagnóstico e tratamento + nutricionista para um plano que respeite seus sintomas e sua rotina.", "foto dela no consultório, sem paciente"),
  L("Salve e compartilhe com quem convive com a endometriose. 🍀", "foto da mesa posta")
 ],
 "leg": "Não existe dieta que cure endometriose. 🤎\nAlguns estudos sugerem que um padrão rico em vegetais, fibras e ômega-3 pode ajudar no bem-estar, mas a evidência ainda é limitada.\nCortar alimentos por conta própria pode fazer mais mal que bem.\nAcompanhamento médico e nutricional individual é o caminho.",
 "tags": BASE + " #endometriose #saudeginecologica",
 "st": "Manhã: 'Hoje no feed: endometriose e alimentação, com sinceridade'. Almoço: prato colorido dela. Noite: caixinha 'Você convive com endometriose? O que te ajuda?'.",
 "ia": "Peça ao ChatGPT para listar revisões recentes sobre dieta e endometriose e confira as fontes no PubMed antes de citar; no Canva, use ícones simples em vez de fotos de corpo."
},
{
 "d": "2027-02-23", "f": "R", "p": "nutri", "h": "19:00",
 "t": "Vitamina D e sol em Salvador",
 "g": "Mora em Salvador e tem vitamina D baixa? Acontece.",
 "obj": "Explicar sol, exame e suplementação de vitamina D com cautela e orientação profissional.",
 "cen": "praia",
 "roupa": "vestido leve liso cor de areia, chapéu de palha (cena dela), brinco pequeno",
 "cenas": [
  S("0–5 s", "Mora em Salvador e tem vitamina D baixa? Acontece.", "Sol em Salvador ≠ vitamina D garantida", "close dela no Porto da Barra, fim de tarde, câmera na mão"),
  S("5–18 s", "A maior parte da vitamina D vem da pele, quando ela recebe sol. Poucos alimentos têm quantidades relevantes, como ovos e alguns produtos enriquecidos.", "Principal fonte: sol na pele", "B-roll de sol no mar e pessoas caminhando na orla", "Pexels: 'Salvador Bahia beach sunset' — cobrir de 6 a 14 s"),
  S("18–32 s", "Mas morar em cidade de sol não garante níveis adequados. Rotina em ambiente fechado, protetor solar, tom de pele e idade interferem.", "Trabalho fechado · protetor · pele · idade", "plano médio dela caminhando na areia; narração gravada depois"),
  S("32–46 s", "O tempo de sol ideal muda de pessoa pra pessoa, e o cuidado com a pele também importa. Vale conversar com seu médico ou dermatologista sobre isso.", "Exposição segura: converse com seu médico", "detalhe de braços ao sol, chapéu de palha"),
  S("46–58 s", "E suplemento? Só com exame e orientação. Vitamina D em excesso também faz mal.", "Exame primeiro. Suplemento só com orientação.", "close dela, pôr do sol ao fundo")
 ],
 "leg": "Salvador tem sol, mas isso não garante vitamina D adequada.\nRotina em lugar fechado, protetor, tom de pele e idade interferem.\nO exame mostra como você está.\nSuplemento só com orientação: em excesso, a vitamina D também faz mal.",
 "tags": BASE + " #vitaminad #salvadorbahia",
 "st": "Manhã: enquete 'Já fez exame de vitamina D?'. Almoço: foto dela tomando um solzinho na janela. Noite: caixinha de dúvidas sobre vitamina D.",
 "ia": "Grave as imagens da orla sem falar e narre depois com microfone de lapela em casa; no CapCut, use 'Redução de ruído' no áudio da narração."
},
{
 "d": "2027-02-24", "f": "C", "p": "comida", "h": "12:00",
 "t": "Café da manhã baiano e nutritivo",
 "g": "Café da manhã baiano já é nutritivo. A gente só organiza.",
 "obj": "Valorizar o café da manhã regional e mostrar como montar combinações equilibradas.",
 "cen": "mesa",
 "roupa": "blusa lisa laranja, brinco de argola dourada",
 "slides": [
  L("Café da manhã baiano e nutritivo 🤎", "foto dela na mesa posta com cuscuz, aipim, ovos, frutas e café"),
  L("Não precisa de granola importada nem pão especial. A comida da nossa terra já tem tudo o que precisa.", "fundo liso areia, texto"),
  L("Base de energia:\nCuscuz de milho, aipim cozido, inhame, batata-doce ou banana-da-terra.", "foto de cuscuz, aipim e banana-da-terra em louça simples"),
  L("Proteína:\nOvo (mexido, cozido ou frito), queijo coalho, iogurte ou feijão do dia anterior.", "foto de ovos mexidos e queijo coalho assado"),
  L("Fruta:\nMamão, manga, banana, cajá, umbu, abacaxi. Fruta da estação é mais barata e saborosa.", "Pexels: 'tropical fruits mango papaya'"),
  L("Gordura boa e sabor:\nUm fio de azeite, manteiga com moderação, coco ralado ou castanha.", "foto de coco ralado e castanhas"),
  L("Exemplos prontos:\n• Cuscuz + ovo + mamão\n• Aipim + queijo coalho + manga\n• Banana-da-terra + ovo mexido + café com leite", "três fotos lado a lado"),
  L("Opção 100% vegetal: cuscuz com tofu mexido ou feijão + fruta + café.", "foto de cuscuz com tofu mexido e coentro"),
  L("Qual é o seu café da manhã de raiz? 🍀", "foto dela rindo, xícara na mão")
 ],
 "leg": "Café da manhã baiano é comida de verdade. 🤎\nCombine uma base (cuscuz, aipim, banana-da-terra), uma proteína (ovo, queijo, feijão) e uma fruta.\nSimples, barato e nutritivo.\nMe conta o seu café de raiz nos comentários.",
 "tags": BASE + " #cafedamanha #comidabaiana",
 "st": "Manhã: foto do café da manhã dela hoje. Almoço: enquete 'Cuscuz ou aipim?'. Noite: repost de comentários com os cafés das seguidoras.",
 "ia": "Monte a mesa uma vez e fotografe de cima e de lado; no Canva, use a ferramenta 'Remover fundo' para criar os ícones de cuscuz, ovo e fruta."
},
{
 "d": "2027-02-25", "f": "R", "p": "ciclo", "h": "19:00",
 "t": "Cansaço o tempo todo?",
 "g": "Cansaço o tempo todo não é normal. Vale investigar.",
 "obj": "Listar causas comuns de cansaço para investigar com o médico, sem autodiagnóstico.",
 "cen": "casa",
 "roupa": "blusa lisa azul-petróleo, brinco pequeno",
 "cenas": [
  S("0–4 s", "Cansaço o tempo todo não é normal. Vale investigar.", "Cansada o tempo todo? 🤎", "close, tom calmo"),
  S("4–16 s", "Um: sono. Dormir pouco ou mal, por muitas noites, cansa mais do que a gente imagina. Quantidade e qualidade contam.", "1. Sono", "plano médio; B-roll de mulher acordando cansada", "Pexels: 'woman waking up tired' — cobrir de 8 a 14 s"),
  S("16–28 s", "Dois: ferro e vitamina B12. A falta de qualquer um pode causar cansaço. Menstruação intensa aumenta a perda de ferro, e quem é vegetariana precisa ficar de olho na B12.", "2. Ferro e B12", "plano médio, gesticulando"),
  S("28–38 s", "Três: vitamina D. Níveis baixos são comuns e podem estar ligados a cansaço e fraqueza muscular.", "3. Vitamina D", "close"),
  S("38–48 s", "Quatro: tireoide. Alterações na tireoide, como o hipotireoidismo, podem deixar a pessoa mais lenta e cansada.", "4. Tireoide", "plano médio; B-roll de exame de sangue", "Pixabay: 'blood test tubes lab' — cobrir de 40 a 46 s"),
  S("48–58 s", "Não suplemente por conta própria. Leve essa lista ao seu médico e peça uma avaliação.", "Leve essa lista ao seu médico", "close, acolhedora")
 ],
 "leg": "Cansaço constante merece atenção, não só café. 🤎\nPontos para investigar com seu médico: sono, ferro e B12, vitamina D e tireoide.\nSuplementar sem exame pode mascarar o problema.\nSalve e leve na próxima consulta.",
 "tags": BASE + " #cansaco #exames",
 "st": "Manhã: enquete 'De 0 a 10, quão cansada você está?' (slider). Almoço: prato dela com feijão e laranja. Noite: 'Lista para levar ao médico' em story para salvar.",
 "ia": "No CapCut, crie um 'modelo' com os números 1–4 no canto e reuse nos próximos Reels em lista; agiliza a edição."
},
{
 "d": "2027-02-27", "f": "R", "p": "comida", "h": "18:00",
 "t": "Cuscuz completo em 10 minutos",
 "g": "Cuscuz completo em 10 minutos. Bora?",
 "obj": "Ensinar um cuscuz rápido, nutritivo e popular, com versão vegetal.",
 "cen": "cozinha",
 "roupa": "blusa lisa amarela, avental de linho, cabelo preso, brinco pequeno",
 "cenas": [
  S("0–3 s", "Cuscuz completo em 10 minutos. Bora?", "Cuscuz completo em 10 min", "câmera de cima, cuscuzeira e ingredientes em potinhos"),
  S("3–14 s", "Hidrata o flocão de milho com água e uma pitada de sal, até ficar úmido. Coloca na cuscuzeira e deixa no vapor.", "Flocão + água + sal → cuscuzeira", "câmera de cima, mãos misturando o flocão"),
  S("14–28 s", "Enquanto isso, refoga cebola, tomate e um pouco de pimentão. Junta dois ovos mexidos. Quem não come ovo pode usar tofu amassado com cúrcuma.", "Refogado + ovo (ou tofu)", "câmera de cima, frigideira"),
  S("28–40 s", "Tem cenoura ralada ou couve? Vai pra frigideira também. Mais cor, mais fibra.", "Bônus: cenoura ou couve", "câmera de cima, adicionando cenoura ralada"),
  S("40–52 s", "Cuscuz pronto, monta o prato: cuscuz, o refogado por cima e coentro. Se quiser, uma fruta de sobremesa.", "Montagem + coentro", "plano de cima do prato montado; depois ela prova e sorri"),
  S("52–58 s", "Barato, rápido e de comer rezando. Salva pra fazer amanhã!", "Salve a receita 🍀", "close dela segurando o prato")
 ],
 "leg": "Cuscuz completo em 10 minutos. 🍀\nFlocão de milho, água e sal na cuscuzeira.\nRefogado de cebola, tomate, pimentão, ovo (ou tofu) e cenoura.\nFinaliza com coentro. Café, almoço ou jantar, serve pra tudo.",
 "tags": BASE + " #cuscuz #receitarapida",
 "st": "Manhã: enquete 'Cuscuz no café ou na janta?'. Almoço: bastidor da gravação na cozinha. Noite: receita em texto no story para salvar.",
 "ia": "Use o 'Corte por batida' do CapCut com uma música leve de forró para acelerar os passos; mantenha a narração por cima."
}
]
json.dump(posts, open("/home/claude/jade-sistema/data/posts-3.part2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(posts))
