// Theme toggle + persistence
const root = document.body;
const THEME_KEY = "tattoo_theme";
const NOTES_KEY = "tattoo_notes";
const CHECK_KEY = "tattoo_checks_v1";

function setTheme(mode){
  root.classList.remove("light","dark");
  root.classList.add(mode);
  localStorage.setItem(THEME_KEY, mode);
}
(function initTheme(){
  const mode = localStorage.getItem(THEME_KEY) || "light";
  setTheme(mode);
})();

document.getElementById("toggle-theme")?.addEventListener("click", () => {
  setTheme(root.classList.contains("light") ? "dark" : "light");
});

// Print
document.getElementById("print-page")?.addEventListener("click", () => window.print());

// Scratchpad (notes)
const sp = document.getElementById("scratchpad");
if (sp){
  sp.value = localStorage.getItem(NOTES_KEY) || "";
  sp.addEventListener("input", () => localStorage.setItem(NOTES_KEY, sp.value));
}

// Global search
const searchInput = document.getElementById("global-search");
const searchBtn = document.getElementById("search-btn");
const searchResults = document.getElementById("search-results");

async function doSearch(q){
  const semantic = document.getElementById('semantic-toggle')?.checked;
  const api = semantic ? '/api/semantic?q='+encodeURIComponent(q) : '/api/search?q='+encodeURIComponent(q);
  const res = await fetch(api);
  const data = await res.json();
  const frag = document.createDocumentFragment();
  searchResults.innerHTML = "";
  data.forEach(item => {
    if(item.score){ /* semantic mode */
      if(item.type==='module'){
        const a=document.createElement('a');
        a.href=`/module/${item.module_id}`;
        a.textContent=`🔎 ${item.title} (score: ${item.score.toFixed(2)})`;
        frag.appendChild(a);
        return;
      }
      if(item.type==='section'){
        const a=document.createElement('a');
        a.href=`/module/${item.module_id}#s${item.section_index}`;
        a.textContent=`🔎 ${item.module_title} → ${item.section_title} (score: ${item.score.toFixed(2)})`;
        frag.appendChild(a);
        return;
      }
    }

    let a = document.createElement("a");
    if (item.type === "module"){
      a.href = `/module/${item.id}`;
      a.textContent = `📘 ${item.title}`;
    } else if (item.type === "section"){
      a.href = `/module/${item.module_id}#s${item.section_index}`;
      a.textContent = `🧩 ${item.module_title} → ${item.section_title}`;
    } else if (item.type === "glossary"){
      a.href = `/glosario`;
      a.textContent = `📚 Glosario → ${item.term}`;
    }
    frag.appendChild(a);
  });
  if (!data.length){
    const span = document.createElement("span");
    span.textContent = "Sin resultados.";
    searchResults.appendChild(span);
  } else {
    searchResults.appendChild(frag);
  }
}
searchBtn?.addEventListener("click", () => searchInput.value.trim() && doSearch(searchInput.value.trim()));
searchInput?.addEventListener("keydown", (e) => { if(e.key==="Enter" && searchInput.value.trim()) doSearch(searchInput.value.trim()) });

// Glossary page hydration
async function renderGlossary(){
  const box = document.getElementById("glossary-list");
  if (!box) return;
  const res = await fetch("/api/glossary");
  const data = await res.json();
  let all = data;

  const input = document.getElementById("glossary-search");
  function draw(list){
    box.innerHTML = "";
    list.forEach(g => {
      const div = document.createElement("div");
      div.className = "term";
      div.innerHTML = `<h4>${g.term}</h4><p>${g.definition}</p>`;
      box.appendChild(div);
    });
  }
  draw(all);
  input.addEventListener("input", () => {
    const q = input.value.toLowerCase();
    draw(all.filter(g => (g.term + " " + g.definition).toLowerCase().includes(q)));
  });
}
renderGlossary();

// Checklists
async function renderChecklists(){
  const wrap = document.getElementById("checklists-container");
  if (!wrap) return;
  const res = await fetch("/api/checklists");
  const data = await res.json();
  const saved = JSON.parse(localStorage.getItem(CHECK_KEY) || "{}");

  function drawList(name, items){
    const div = document.createElement("div");
    div.className = "list";
    const h = document.createElement("h3");
    h.textContent = name;
    div.appendChild(h);
    items.forEach((txt, i) => {
      const row = document.createElement("div");
      row.className = "check-item";
      const id = `${name}:${i}`;
      const cb = document.createElement("input");
      cb.type = "checkbox";
      cb.checked = !!saved[id];
      cb.addEventListener("change", () => {
        saved[id] = cb.checked;
        localStorage.setItem(CHECK_KEY, JSON.stringify(saved));
      });
      const label = document.createElement("label");
      label.textContent = txt;
      label.htmlFor = id;
      row.appendChild(cb);
      row.appendChild(label);
      div.appendChild(row);
    });
    wrap.appendChild(div);
  }

  Object.keys(data).forEach(k => drawList(k, data[k]));

  document.getElementById("print-checklists")?.addEventListener("click", () => window.print());
}
renderChecklists();

// Voltage calculator
document.getElementById("calc-btn")?.addEventListener("click", async () => {
  const style = document.getElementById("style-select").value;
  const skin = document.getElementById("skin-select").value;
  const res = await fetch(`/api/tools/voltage?style=${encodeURIComponent(style)}&skin=${encodeURIComponent(skin)}`);
  const data = await res.json();
  document.getElementById("calc-output").innerHTML = `<strong>Rango sugerido:</strong> ${data.vmin}–${data.vmax} V <br><small>Empieza en el mínimo y ajusta por sonido/feedback de la piel.</small>`;
});

// Images page boot
import('/static/js/imggen.js').catch(()=>{});


// ---------- Greywash Calculator ----------
(function(){
  // UI inline in tools-drawer
  const drawer = document.getElementById("tools-drawer");
  if(!drawer) return;
  const wrap = document.createElement("div");
  wrap.className = "tool";
  wrap.innerHTML = `
    <h3>Greywash (4–6 copas)</h3>
    <label>Serie estándar
      <select id="gw-presets">
        <option value="1:1,1:3,1:5,1:8">4 copas: 1:1, 1:3, 1:5, 1:8</option>
        <option value="1:1,1:3,1:5,1:8,1:12">5 copas: +1:12</option>
        <option value="1:1,1:3,1:5,1:8,1:12,1:16">6 copas: +1:16</option>
      </select>
    </label>
    <label>Volumen por copa (ml) <input id="gw-ml" type="number" value="10"></label>
    <button id="gw-calc">Calcular</button>
    <div id="gw-out" class="calc-output"></div>
  `;
  drawer.appendChild(wrap);
  document.getElementById("gw-calc").addEventListener("click", ()=>{
    const ratios = document.getElementById("gw-presets").value.split(",");
    const ml = parseFloat(document.getElementById("gw-ml").value||"10");
    const rows = ratios.map(r => {
      const [n,d] = r.split(":").map(Number);
      const ink = +(ml*(n/d)).toFixed(1);
      const dil = +(ml - ink).toFixed(1);
      return `<tr><td>${r}</td><td>${ink} ml</td><td>${dil} ml</td></tr>`;
    }).join("");
    document.getElementById("gw-out").innerHTML = `<table class="params"><thead><tr><th>Dilución</th><th>Tinta</th><th>Mezclador</th></tr></thead><tbody>${rows}</tbody></table>`;
  });
})();

// ---------- Estimador de Sesión (S/M/L + zona) ----------
(function(){
  const drawer = document.getElementById("tools-drawer");
  if(!drawer) return;
  const wrap = document.createElement("div");
  wrap.className = "tool";
  wrap.innerHTML = `
    <h3>Estimador de Tiempo</h3>
    <label>Estilo
      <select id="estilo">
        <option>Fine Line</option><option>Realismo</option><option>Tradicional</option>
        <option>Blackwork</option><option>Geométrico</option><option>Lettering</option>
      </select>
    </label>
    <label>Tamaño
      <select id="tam"><option>S</option><option selected>M</option><option>L</option></select>
    </label>
    <label>Zona
      <select id="zona"><option>Neutra</option><option>Alta fricción</option><option>Muy dolorosa</option></select>
    </label>
    <button id="tcalc">Calcular</button>
    <div id="tout" class="calc-output"></div>
  `;
  drawer.appendChild(wrap);
  document.getElementById("tcalc").addEventListener("click", ()=>{
    const base = { "Fine Line":[1,2,3], "Realismo":[3,5,8], "Tradicional":[2,3,4], "Blackwork":[3,5,9], "Geométrico":[2,3,5], "Lettering":[1,2,3] };
    const zonaK = { "Neutra":1.0, "Alta fricción":1.2, "Muy dolorosa":1.35 };
    const est = document.getElementById("estilo").value;
    const tam = document.getElementById("tam").value;
    const z = document.getElementById("zona").value;
    const idx = {"S":0,"M":1,"L":2}[tam];
    const horas = (base[est]||[2,3,4])[idx]*zonaK[z];
    document.getElementById("tout").innerHTML = `≈ <b>${horas.toFixed(1)} h</b> (orientativo)`;
  });
})();
