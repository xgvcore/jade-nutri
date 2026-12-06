// Câmera com teleprompter: grava no próprio app, com o roteiro rolando na tela.
import * as St from "./store.js";
import { esc, $, toast, setOverlay, ignoreNextPop } from "./ui.js";
import { blobSet } from "./db.js";
import { scriptText } from "./content.js";

function pickMime() {
  const opts = ["video/mp4;codecs=avc1.640028,mp4a.40.2", "video/mp4;codecs=avc1,mp4a", "video/mp4", "video/webm;codecs=vp9,opus", "video/webm;codecs=vp8,opus", "video/webm"];
  for (const o of opts) if (window.MediaRecorder && MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(o)) return o;
  return "";
}

export async function record(post, onSaved) {
  if (!navigator.mediaDevices?.getUserMedia || !window.MediaRecorder) { toast("Este navegador não grava vídeo. Use o botão 'Câmera do celular'.", 4000); return; }
  const text = post ? scriptText(post) : "";
  const root = document.createElement("div"); root.className = "rec";
  root.innerHTML = `<video playsinline muted autoplay></video><div class="grid" hidden></div>
    <div class="prompt"><div id="ptx">${esc(text || "Sem roteiro. Fale livremente :)").replace(/\n/g, "<br>")}</div></div>
    <div class="count" id="cnt"></div><div class="timer" id="tm" hidden>00:00</div>
    <div class="ctl"><div class="row" style="justify-content:space-between;margin-bottom:10px">
      <button id="cl">✕ Fechar</button><button id="fl">↺ Virar</button><button id="gr">Grade</button></div>
      <div class="row" style="justify-content:space-between">
        <label style="color:#fff;font-size:13px;flex:1">Velocidade do texto<br><input type="range" id="sp" min="10" max="90" value="${St.S.ui.velTele || 35}"></label>
        <button class="shoot" id="sh" aria-label="Gravar"></button>
        <label style="color:#fff;font-size:13px;flex:1;text-align:right">Letra<br><input type="range" id="fs" min="18" max="40" value="${St.S.ui.letraTele || 26}"></label></div></div>`;
  document.body.appendChild(root);
  try { history.pushState({ rec: 1 }, ""); } catch (e) {}
  setOverlay(() => close(true));
  const video = $("video", root), ptx = $("#ptx", root);
  ptx.style.fontSize = ($("#fs", root).value) + "px";
  let contando = false, facing = "user", stream = null, rec = null, chunks = [], t0 = 0, raf = 0, off = 0, tick = 0;

  async function start() {
    if (stream) stream.getTracks().forEach(t => t.stop());
    try {
      stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: facing, width: { ideal: 1080 }, height: { ideal: 1920 }, frameRate: { ideal: 30 } }, audio: { echoCancellation: true, noiseSuppression: true } });
    } catch (e) {
      try { stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: facing }, audio: true }); }
      catch (e2) { close(); toast("Não consegui abrir a câmera. Permita o acesso à câmera e ao microfone nas configurações do navegador.", 5000); return; }
    }
    video.srcObject = stream; video.style.transform = facing === "user" ? "scaleX(-1)" : "";
  }
  let fechado = false;
  function close(fromPop) { if (fechado) return; fechado = true; setOverlay(null); cancelAnimationFrame(raf); clearInterval(tick); if (rec && rec.state !== "inactive") { rec.onstop = null; rec.stop(); } if (stream) stream.getTracks().forEach(t => t.stop()); root.remove(); if (fromPop !== true) { ignoreNextPop(); try { history.back(); } catch (e) {} } }
  function scroll(ts) {
    const sp = Number($("#sp", root).value) / 30; off += sp; ptx.style.transform = `translateY(${-off}px)`; raf = requestAnimationFrame(scroll);
  }
  async function countdown() { const c = $("#cnt", root); for (const n of [3, 2, 1]) { c.textContent = n; await new Promise(r => setTimeout(r, 800)); } c.textContent = ""; }
  async function toggle() {
    const sh = $("#sh", root);
    if (rec && rec.state === "recording") { rec.stop(); return; }
    if (contando) return; contando = true; sh.disabled = true;
    await countdown(); contando = false; sh.disabled = false; if (fechado) return;
    const mime = pickMime(); chunks = [];
    try { rec = new MediaRecorder(stream, mime ? { mimeType: mime, videoBitsPerSecond: 8_000_000, audioBitsPerSecond: 160_000 } : undefined); }
    catch (e) { rec = new MediaRecorder(stream); }
    rec.ondataavailable = e => e.data.size && chunks.push(e.data);
    rec.onstop = async () => {
      cancelAnimationFrame(raf); clearInterval(tick); sh.classList.remove("on"); $("#tm", root).hidden = true;
      const type = (rec.mimeType || mime || "video/webm").split(";")[0];
      const blob = new Blob(chunks, { type });
      if (!blob.size) return toast("A gravação ficou vazia. Tente de novo.");
      const id = St.uid("v"); await blobSet(id, blob);
      St.S.editor.videos.push({ id, nome: post ? `Gravação · ${post.t}` : "Gravação", criado: St.nowISO(), postId: post?.id || null, tipo: type, tam: blob.size });
      if (post) { post.videoId = id; if (post.status === "planejado") post.status = "gravado"; }
      St.save(); close(); toast("Vídeo guardado! Abra 'Editar vídeo' para cortar e legendar."); onSaved && onSaved(id);
    };
    rec.start(1000); sh.classList.add("on"); off = 0; raf = requestAnimationFrame(scroll);
    t0 = Date.now(); const tm = $("#tm", root); tm.hidden = false;
    tick = setInterval(() => { const s = Math.floor((Date.now() - t0) / 1000); tm.textContent = `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`; }, 500);
  }
  $("#cl", root).onclick = () => close();
  $("#fl", root).onclick = () => { if (rec && rec.state === "recording") return; facing = facing === "user" ? "environment" : "user"; start(); };
  $("#gr", root).onclick = () => { const g = $(".grid", root); g.hidden = !g.hidden; };
  $("#sh", root).onclick = toggle;
  $("#sp", root).oninput = e => { St.S.ui.velTele = Number(e.target.value); St.save(); };
  $("#fs", root).oninput = e => { ptx.style.fontSize = e.target.value + "px"; St.S.ui.letraTele = Number(e.target.value); St.save(); };
  await start();
}
