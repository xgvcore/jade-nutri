import * as St from "../store.js";
import { esc, $, sheet, closeSheet, toast, field, formData, fmtMoney, parseMoney } from "../ui.js";

const PLANO = [
  ["Mês 1 · Começar", ["Instalar o app e configurar consultas e Pix", "Arrumar a bio do Instagram: quem você ajuda + link de agendamento", "Postar 5x por semana seguindo o calendário", "Responder todos os comentários na primeira hora"]],
  ["Mês 2 · Constância", ["Gravar os Reels da semana no domingo", "Criar 3 destaques: Sobre mim, Consultas, Receitas", "Primeira análise do mês com a IA", "Contar para 20 amigas e conhecidas que você está atendendo"]],
  ["Mês 3 · Primeiras pacientes", ["Meta: 4 consultas no mês", "Pedir depoimento (só em texto, com autorização)", "Fazer uma live ou caixinha de perguntas por semana", "Usar o questionário pré-consulta"]],
  ["Mês 4 · Parcerias", ["Conversar com 3 lugares: estúdio de yoga, loja de produtos naturais, academia", "Propor uma roda de conversa gratuita sobre TPM e alimentação", "Fazer um Reels em parceria (collab) com outro perfil de saúde da mulher"]],
  ["Mês 5 · Autoridade", ["Escrever 1 material educativo por semana (Materiais)", "Participar de um evento ou congresso de nutrição", "Começar uma especialização ou curso de aprofundamento em saúde da mulher"]],
  ["Mês 6 · Revisão", ["Comparar os 6 meses no Financeiro", "Rever preço da consulta", "Ver quais temas mais deram resultado e dobrar neles"]],
  ["Mês 7 · Online", ["Divulgar o atendimento online para o Brasil todo", "Ativar a página de agendamento", "Criar um pacote de acompanhamento (consulta + retorno + suporte por mensagem)"]],
  ["Mês 8 · Produto", ["Criar um e-book simples (ex.: cardápio vegetariano para a TPM)", "Lançar para a sua lista do WhatsApp e do Instagram"]],
  ["Mês 9 · Grupo", ["Testar um grupo de acompanhamento de mulheres (online, 4 semanas)", "Usar as perguntas do grupo como ideias de posts"]],
  ["Mês 10 · Palestras", ["Oferecer palestra em empresas no mês da mulher (março) e no Outubro Rosa", "Montar uma apresentação padrão de 30 minutos"]],
  ["Mês 11 · Rede", ["Fazer parceria com ginecologistas e endocrinologistas para indicação mútua", "Conhecer outras nutricionistas de Salvador e trocar indicações"]],
  ["Mês 12 · Próximo nível", ["Revisar o ano inteiro com a IA", "Definir metas do ano 2", "Decidir se é hora de investir em ferramentas pagas ou em uma sala própria"]]
];

export function render(root) {
  const C = St.S.carreira; C.checks = C.checks || {}; C.metas = C.metas || { seguidores: "", pacientesMes: "", faturamento: "", atuaisSeguidores: "" };
  const mes = St.today().slice(0, 7);
  const consMes = St.S.eventos.filter(e => e.tipo === "consulta" && e.status === "realizada" && e.inicio.startsWith(mes)).length;
  const fatMes = St.S.fin.filter(f => f.tipo === "entrada" && f.pago && (f.data || "").startsWith(mes)).reduce((a, f) => a + Number(f.valor || 0), 0);
  const M = C.metas, pct = (a, b) => b ? Math.min(100, Math.round(a / b * 100)) : 0;
  const tot = PLANO.reduce((a, [, l]) => a + l.length, 0), feitos = Object.values(C.checks).filter(Boolean).length;
  root.innerHTML = `<div class="top"><div class="wrap"><h1>Plano de carreira</h1><p>Um passo de cada vez para virar referência em saúde da mulher.</p></div></div>
  <div class="wrap">
    <div class="card"><div class="row"><h3 class="sp">Metas</h3><button class="btn sec sm" id="em">Editar</button></div>
      <p class="small">Consultas este mês: <b>${consMes}</b>${M.pacientesMes ? ` de ${esc(M.pacientesMes)}` : ""}</p><div class="bar"><i style="width:${pct(consMes, Number(M.pacientesMes))}%"></i></div>
      <p class="small" style="margin-top:8px">Faturamento este mês: <b>${fmtMoney(fatMes)}</b>${M.faturamento ? ` de ${fmtMoney(parseMoney(M.faturamento))}` : ""}</p><div class="bar"><i style="width:${pct(fatMes, parseMoney(M.faturamento))}%"></i></div>
      <p class="small" style="margin-top:8px">Seguidores: <b>${esc(M.atuaisSeguidores || "—")}</b>${M.seguidores ? ` de ${esc(M.seguidores)}` : ""}</p><div class="bar"><i style="width:${pct(Number(M.atuaisSeguidores), Number(M.seguidores))}%"></i></div></div>
    <p class="small muted">${feitos} de ${tot} passos feitos. Não precisa seguir à risca: adapte ao seu ritmo.</p>
    ${PLANO.map(([t, l], i) => `<details class="card line" ${l.some((_, j) => !C.checks[i + "." + j]) && PLANO.slice(0, i).every((x, k) => x[1].every((_, j) => C.checks[k + "." + j])) ? "open" : ""}><summary><b>${t}</b> <small class="muted">${l.filter((_, j) => C.checks[i + "." + j]).length}/${l.length}</small></summary>
      ${l.map((x, j) => `<label class="ck"><input type="checkbox" data-c="${i}.${j}" ${C.checks[i + "." + j] ? "checked" : ""}> ${esc(x)}</label>`).join("")}</details>`).join("")}
  </div>`;
  root.onchange = e => { const c = e.target.dataset.c; if (c) { C.checks[c] = e.target.checked; St.save(); if (e.target.checked) toast("Mais um passo 🤎"); } };
  $("#em", root).onclick = () => sheet({ title: "Metas", body: `${field("pacientesMes", "Consultas por mês", M.pacientesMes, { attrs: 'inputmode="numeric"' })}${field("faturamento", "Faturamento por mês (R$)", M.faturamento, { attrs: 'inputmode="decimal"' })}${field("atuaisSeguidores", "Seguidores hoje", M.atuaisSeguidores, { attrs: 'inputmode="numeric"' })}${field("seguidores", "Meta de seguidores", M.seguidores, { attrs: 'inputmode="numeric"' })}`,
    foot: `<button class="btn block" id="ok">Salvar</button>`, onMount: el => { $("#ok", el).onclick = () => { Object.assign(M, formData(el)); St.save(); closeSheet(); render(root); }; } });
}
