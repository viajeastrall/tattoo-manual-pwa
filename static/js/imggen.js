async function generate(){
  const body = {
    prompt: document.getElementById("prompt").value.trim(),
    negative: document.getElementById("negative").value.trim(),
    steps: parseInt(document.getElementById("steps").value || "25", 10),
    guidance: parseFloat(document.getElementById("guidance").value || "7.0"),
    seed: document.getElementById("seed").value ? parseInt(document.getElementById("seed").value, 10) : null,
    width: parseInt(document.getElementById("width").value || "512", 10),
    height: parseInt(document.getElementById("height").value || "512", 10),
    fast: document.getElementById("fast").checked
  };
  const out = document.getElementById("gen-result");
  out.innerHTML = "⏳ Generando...";
  try{
    const res = await fetch("/api/generate-image", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(body)
    });
    const data = await res.json();
    if(!res.ok){ throw new Error(data.error || "Error al generar"); }
    out.innerHTML = `<p>✅ Listo (seed: ${data.seed ?? "auto"})</p><img src="${data.url}" alt="resultado" style="max-width:100%;border-radius:10px;border:1px solid var(--border)">`;
  }catch(e){
    out.textContent = "❌ " + e.message;
  }
}

document.getElementById("gen-btn")?.addEventListener("click", generate);

// Job-queue mode
async function genJob(){
  const body = {
    prompt: document.getElementById("prompt").value.trim(),
    negative: document.getElementById("negative").value.trim(),
    steps: parseInt(document.getElementById("steps").value || "25", 10),
    guidance: parseFloat(document.getElementById("guidance").value || "7.0"),
    seed: document.getElementById("seed").value ? parseInt(document.getElementById("seed").value, 10) : null,
    width: parseInt(document.getElementById("width").value || "512", 10),
    height: parseInt(document.getElementById("height").value || "512", 10),
    fast: document.getElementById("fast").checked
  };
  const out = document.getElementById("gen-result");
  out.innerHTML = "📦 Enviado a la cola…";
  try{
    const sub = await fetch("/api/jobs", {method:"POST", headers:{"Content-Type":"application/json"}, body: JSON.stringify(body)});
    const sd = await sub.json();
    if(!sub.ok) throw new Error(sd.error || "No se pudo crear el job");
    const jid = sd.job_id;
    out.innerHTML = `⏳ Job <code>${jid}</code> en curso…`;
    // poll
    const iv = setInterval(async ()=>{
      const r = await fetch(`/api/jobs/${jid}`);
      const d = await r.json();
      if(!r.ok){ clearInterval(iv); out.textContent = "❌ " + (d.error||"Error"); return; }
      out.innerHTML = `⏳ ${d.status} — ${d.progress||0}%` + (d.url ? `<br><img src="${d.url}" style="max-width:100%;border:1px solid var(--border);border-radius:10px">` : "");
      if(d.status === "done" || d.status === "error") clearInterval(iv);
    }, 800);
  }catch(e){
    out.textContent = "❌ " + e.message;
  }
}
document.getElementById("gen-job-btn")?.addEventListener("click", genJob);
