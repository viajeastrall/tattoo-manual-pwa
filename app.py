import io
import base64
# -*- coding: utf-8 -*-
import json, os
from flask import Flask, render_template, jsonify, request, abort, url_for, send_file, Response, redirect
from dotenv import load_dotenv

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(APP_DIR, "data.json")

def load_data():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_module_by_id(data, module_id):
    for m in data["modules"]:
        if int(m["id"]) == int(module_id):
            return m
    return None

load_dotenv()
app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY","dev")
app.config["TEMPLATES_AUTO_RELOAD"] = True
BRAND_NAME = os.environ.get("BRAND_NAME", "Datura Lab Ink")


@app.route("/")
def index():
    data = load_data()
    return render_template("index.html", data=data)

@app.route("/module/<int:module_id>")
def module_view(module_id):
    data = load_data()
    mod = get_module_by_id(data, module_id)
    if not mod:
        abort(404)
    return render_template("module.html", data=data, mod=mod)

@app.route("/glosario")
def glossary_view():
    data = load_data()
    return render_template("glossary.html", data=data)

@app.route("/checklists")
def checklists_view():
    data = load_data()
    return render_template("checklists.html", data=data)

# ----------------- APIs (para JS) -----------------

# ----------------- Admin Editor -----------------
@app.route("/admin", methods=["GET","POST"])
def admin_editor():
    if not check_auth(request.headers.get("Authorization","")):
        return require_auth()
    if request.method == "POST":
        try:
            payload = request.get_json(force=True)
            new_data = payload.get("data")
            if not isinstance(new_data, dict):
                return jsonify({"ok": False, "error": "Formato inválido"}), 400
            with open(DATA_PATH,"w",encoding="utf-8") as f:
                json.dump(new_data, f, ensure_ascii=False, indent=2)
            return jsonify({"ok": True})
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 500
    data = load_data()
    return render_template("admin.html", data=data)

@app.route("/api/glossary")
def api_glossary():
    data = load_data()
    return jsonify(data.get("glossary", []))

@app.route("/api/modules")
# ----------------- Stencil Converter (OpenCV) -----------------
@app.route("/stencil")
def stencil_page():
    data = load_data()
    return render_template("stencil.html", data=data)

@app.route("/api/stencil", methods=["POST"])
def api_stencil():
    # Expect base64 image data URL in JSON {image: "data:image/...;base64,..."}
    payload = request.get_json(force=True) or {}
    data_url = payload.get("image")
    if not data_url or ";base64," not in data_url:
        return jsonify({"error": "Se requiere imagen base64"}), 400
    b64 = data_url.split(",")[1]
    raw = base64.b64decode(b64)
    import numpy as np
    arr = np.frombuffer(raw, dtype=np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)

    # Convert to stencil-like: grayscale -> blur -> edges -> threshold
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5,5), 0)
    edges = cv2.Canny(gray, 60, 120)
    # invert & thicken lines
    kernel = np.ones((2,2), np.uint8)
    lines = cv2.dilate(edges, kernel, iterations=1)
    stencil = 255 - lines

    out_dir = os.path.join(APP_DIR, "static", "images", "generated")
    os.makedirs(out_dir, exist_ok=True)
    fname = f"stencil_{int(__import__('time').time()*1000)}.png"
    out_path = os.path.join(out_dir, fname)
    cv2.imwrite(out_path, stencil)

    rel = os.path.relpath(out_path, os.path.join(APP_DIR, "static"))
    url = url_for("static", filename=rel.replace("\\","/"))
    return jsonify({"url": url})

def api_modules():
    data = load_data()
    return jsonify(data.get("modules", []))


# ----------------- PDF Export -----------------
def build_pdf_bytes(data: dict) -> bytes:
    PAGE_W, PAGE_H = A4
    M=(18*mm,18*mm,18*mm,18*mm)
    ACC=colors.HexColor("#E53935")
    S=getSampleStyleSheet()
    S.add(ParagraphStyle(name="TitleElite", fontSize=26, leading=30, textColor=ACC, alignment=TA_CENTER, spaceAfter=10))
    S.add(ParagraphStyle(name="Subtitle", fontSize=14, leading=18, alignment=TA_CENTER, spaceAfter=20))
    S.add(ParagraphStyle(name="H1Elite", parent=S["Heading1"], fontSize=18, leading=22, textColor=ACC, spaceBefore=12, spaceAfter=8))
    S.add(ParagraphStyle(name="H2Elite", parent=S["Heading2"], fontSize=13, leading=16, spaceBefore=10, spaceAfter=6))
    S.add(ParagraphStyle(name="BodyElite", parent=S["BodyText"], fontSize=10.5, leading=14, alignment=TA_JUSTIFY, spaceAfter=4))
    S.add(ParagraphStyle(name="BulletElite", parent=S["BodyText"], fontSize=10.5, leading=14, leftIndent=12, bulletIndent=0, spaceAfter=2))
    S.add(ParagraphStyle(name="SmallElite", parent=S["BodyText"], fontSize=8.5, leading=12, textColor=colors.gray))

    def footer(c, d):
        c.saveState(); c.setFillColor(colors.gray); c.setFont("Helvetica",9)
        c.drawRightString(PAGE_W - M[1], 12*mm, f"Página {d.page}")
        c.setFillColor(ACC); c.setFont("Helvetica-Bold",9)
        c.drawString(M[0], 12*mm, f"{BRAND_NAME} — Manual Profesional (Edición Elite)")
        c.restoreState()

    frame=Frame(M[0],M[3], PAGE_W-M[0]-M[1], PAGE_H-M[2]-M[3], id='F')
    doc=BaseDocTemplate(None, pagesize=A4, pageTemplates=[PageTemplate(id='T', frames=[frame], onPage=footer)],
                        leftMargin=M[0], rightMargin=M[1], topMargin=M[2], bottomMargin=M[3])

    story=[]

    from reportlab.platypus.doctemplate import SimpleDocTemplate
    # Portada
    story += [Spacer(1,40),
              Paragraph("Manual Profesional de Tatuaje — Edición Elite", S["TitleElite"]),
              Paragraph(BRAND_NAME, S["Subtitle"]),
              Spacer(1,12),
              Paragraph("Estándares internacionales · Minimalista · Preciso · 100 % funcional", S["SmallElite"]),
              Spacer(1,200),
              Paragraph("© 2025 Datura Lab Ink · Revisa normativas locales vigentes.", S["SmallElite"]),
              PageBreak()]

    toc=TableOfContents()
    toc.levelStyles=[
      ParagraphStyle(fontName='Helvetica-Bold', name='TOC1', leftIndent=10, firstLineIndent=-5, spaceBefore=4, leading=12),
      ParagraphStyle(fontName='Helvetica', name='TOC2', leftIndent=20, firstLineIndent=-5, spaceBefore=2, leading=11),
    ]
    story += [Paragraph("Contenido", S["H1Elite"]), Spacer(1,6), toc, PageBreak()]

    def add_h1(txt):
        p=Paragraph(txt, S["H1Elite"]); story.append(p)
        p.canv_hook=lambda c,d: d.notify('TOCEntry',(0,txt,d.page))
    def add_h2(txt):
        p=Paragraph(txt, S["H2Elite"]); story.append(p)
        p.canv_hook=lambda c,d: d.notify('TOCEntry',(1,txt,d.page))

    add_h1("Cómo usar este manual")
    story.append(Paragraph("Lee los módulos en orden. Usa la app local para la calculadora y checklists.", S["BodyElite"]))
    story.append(PageBreak())

    for m in data.get("modules",[]):
        add_h1(f"MÓDULO {m['id']} · {m['title']}")
        for s in m.get("sections",[]):
            if s.get("title"): add_h2(s["title"])
            if s.get("content"): story.append(Paragraph(s["content"], S["BodyElite"]))
            for b in s.get("bullets",[]): story.append(Paragraph(f"• {b}", S["BulletElite"]))
            if s.get("params"):
                rows=[["Parámetro","Valor / Rango","Notas"]]
                for p in s["params"]:
                    rows.append([p.get("name",""), p.get("value",""), p.get("notes","")])
                tbl=Table(rows, colWidths=[45*mm,70*mm,50*mm])
                tbl.setStyle(TableStyle([
                    ("BACKGROUND",(0,0),(-1,0),colors.Color(0.9,0.8,0.8, alpha=0.5)),
                    ("LINEBELOW",(0,0),(-1,0),0.8,colors.HexColor("#E53935")),
                    ("BOX",(0,0),(-1,-1),0.6,colors.lightgrey),
                    ("INNERGRID",(0,0),(-1,-1),0.3,colors.lightgrey),
                    ("VALIGN",(0,0),(-1,-1),"TOP"),
                    ("FONTSIZE",(0,0),(-1,-1),9.5),
                ]))
                story.append(tbl)
        story.append(PageBreak())

    add_h1("Anexos · Checklists Operativos")
    for name, items in data.get("checklists",{}).items():
        add_h2(name)
        for it in items:
            story.append(Paragraph(f"☐ {it}", S["BulletElite"]))
    story.append(PageBreak())

    add_h1("Glosario Técnico")
    for g in data.get("glossary",[]):
        story.append(Paragraph(f"<b>{g['term']}.</b> {g['definition']}", S["BodyElite"]))

    # Build into memory
    from reportlab.platypus import SimpleDocTemplate
    from reportlab.platypus.doctemplate import BaseDocTemplate as BDT
    # Use a temp file-like buffer
    import io as _io
    buff=_io.BytesIO()
    doc.filename = buff
    doc.build(story)
    return buff.getvalue()

@app.route("/export/pdf")
def export_pdf():
    # Optional auth: public export is fine; uncomment to restrict
    # if not check_auth(request.headers.get("Authorization","")):
    #     return require_auth()
    data = load_data()
    try:
        pdf_bytes = build_pdf_bytes(data)
        return send_file(io.BytesIO(pdf_bytes), mimetype="application/pdf",
                         download_name="Manual_Profesional_Tatuaje_Elite.pdf", as_attachment=True)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/checklists")
def api_checklists():
    data = load_data()
    return jsonify(data.get("checklists", {}))

@app.route("/api/search")
def api_search():
    q = (request.args.get("q") or "").strip().lower()
    if not q:
        return jsonify([])
    data = load_data()
    results = []
    for m in data["modules"]:
        blob_fields = [m.get("title","")] + [s.get("title","") + " " + s.get("content","") for s in m.get("sections",[])]
        blob = " ".join(blob_fields).lower()
        if q in blob:
            results.append({"type":"module", "id": m["id"], "title": m["title"]})
        else:
            for idx, s in enumerate(m.get("sections", [])):
                if q in (s.get("title","")+ " " + s.get("content","")).lower():
                    results.append({"type":"section", "module_id": m["id"], "module_title": m["title"], "section_index": idx, "section_title": s.get("title","")})
    for g in data.get("glossary", []):
        if q in (g.get("term","") + " " + g.get("definition","")).lower():
            results.append({"type":"glossary", "term": g["term"]})
    return jsonify(results)


# ----------------- Basic Auth (simple) -----------------
def check_auth(auth_header: str) -> bool:
    if not auth_header or not auth_header.startswith("Basic "):
        return False
    try:
        user, pw = base64.b64decode(auth_header.split(" ",1)[1]).decode("utf-8").split(":",1)
    except Exception:
        return False
    return (user == os.environ.get("ADMIN_USER","admin") and pw == os.environ.get("ADMIN_PASS","admin123"))

def require_auth():
    return Response(
        "Auth requerida", 401,
        {"WWW-Authenticate": 'Basic realm="DaturaAdmin"'}
    )

@app.route("/api/tools/voltage")
@app.route("/api/semantic")
def api_semantic():
    q = (request.args.get("q") or "").strip()
    if not q: return jsonify([])
    try:
        res = semantic_search(q, top_k=8)
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def api_voltage():
    """Calculadora simple: estilo + piel -> rango sugerido. Opcionalmente sumar ajuste por piel."""
    style = (request.args.get("style") or "").lower()
    skin = (request.args.get("skin") or "normal").lower()  # thin, normal, thick
    base = {
        "fine line": (5.0, 6.5),
        "microrealismo": (5.0, 6.5),
        "realismo": (5.5, 7.0),
        "tradicional": (7.5, 9.0),
        "neo tradicional": (7.0, 8.5),
        "blackwork": (7.5, 9.0),
        "blackout": (7.5, 9.0),
        "dotwork": (5.5, 6.5),
        "geométrico": (5.5, 6.5),
        "geometrico": (5.5, 6.5),
        "lettering": (6.5, 8.0),
        "acuarela": (6.5, 7.5),
        "sketch": (6.5, 7.5),
        "tribal": (7.5, 9.0),
        "polinesio": (7.5, 9.0),
        "japonés": (7.0, 8.5),
        "japones": (7.0, 8.5),
        "biomecánico": (6.5, 8.0),
        "biomecanico": (6.5, 8.0),
        "chicano": (5.5, 7.0),
        "trash polka": (6.5, 8.0),
        "cover-up": (7.5, 9.0),
        "cover up": (7.5, 9.0),
    }
    rng = base.get(style, (6.5, 8.0))
    adj = 0.0
    if skin.startswith("thin") or skin.startswith("fina"):
        adj = -0.2
    elif skin.startswith("thick") or skin.startswith("gruesa") or skin.startswith("dura"):
        adj = 0.3
    vmin = round(max(4.5, rng[0] + adj), 2)
    vmax = round(min(9.5, rng[1] + adj), 2)
    return jsonify({"style": style, "skin": skin, "vmin": vmin, "vmax": vmax})


from flask import send_from_directory
from werkzeug.utils import secure_filename
from image_gen import generate_image
from semantic_search import semantic_search
from jobqueue import submit_image_job, get_job
import cv2
from PIL import Image, ImageDraw, ImageFont

# PDF export helper (ReportLab)
from reportlab.lib.pagesizes import A4
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors
from reportlab.lib.units import mm


@app.route("/images")
def images_view():
    data = load_data()
    return render_template("images.html", data=data)


@app.route("/api/jobs", methods=["POST"])
def api_jobs_submit():
    payload = request.get_json(force=True) or {}
    prompt = (payload.get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error":"Falta 'prompt'"}), 400
    params = dict(
        prompt=prompt,
        negative=(payload.get("negative") or "").strip(),
        steps=int(payload.get("steps") or 25),
        guidance=float(payload.get("guidance") or 7.0),
        width=int(payload.get("width") or 512),
        height=int(payload.get("height") or 512),
        seed=payload.get("seed"),
        fast=bool(payload.get("fast") or False),
    )
    jid = submit_image_job(params)
    return jsonify({"job_id": jid})

@app.route("/api/jobs/<job_id>")
def api_jobs_status(job_id):
    rec = get_job(job_id)
    if not rec: return jsonify({"error":"Job no encontrado"}), 404
    # Map file path to static URL if done
    if rec.get("status") == "done" and rec.get("result"):
        static_root = os.path.abspath(os.path.join(APP_DIR, "static"))
        fpath = rec["result"]
        if fpath.startswith(static_root):
            rel = fpath[len(static_root):].lstrip(os.sep)
            rec = rec.copy()
            rec["url"] = url_for('static', filename=rel.replace("\\","/"))
    return jsonify(rec)

@app.route("/api/generate-image", methods=["POST"])
def api_generate_image():
    payload = request.get_json(force=True) or {}
    prompt   = (payload.get("prompt") or "").strip()
    if not prompt:
        return jsonify({"error": "Falta 'prompt'."}), 400
    negative = (payload.get("negative") or "").strip()
    steps    = int(payload.get("steps") or 25)
    guidance = float(payload.get("guidance") or 7.0)
    width    = int(payload.get("width") or 512)
    height   = int(payload.get("height") or 512)
    seed     = payload.get("seed")
    fast     = bool(payload.get("fast") or False)

    fpath = generate_image(prompt, negative, steps, guidance, width, height, seed, fast)
    # Convert absolute path to URL under /static/
    static_root = os.path.abspath(os.path.join(APP_DIR, "static"))
    if fpath.startswith(static_root):
        rel = fpath[len(static_root):].lstrip(os.sep)
        url = url_for('static', filename=rel.replace("\\", "/"))
    else:
        url = None
    return jsonify({"url": url, "seed": seed, "fast": fast})

# ----------------- Calculadoras Profesionales -----------------
@app.route("/calculators")
def calculators_view():
    data = load_data()
    return render_template("calculators.html", data=data)

@app.route("/api/calculate-greywash")
def api_greywash():
    from calculators import calculate_greywash
    base_volume = float(request.args.get("volume", 10))
    num_cups = int(request.args.get("cups", 6))
    
    result = calculate_greywash(base_volume, num_cups)
    return jsonify(result)

@app.route("/api/estimate-session")
def api_session_estimate():
    from calculators import estimate_session_time
    style = request.args.get("style", "tradicional")
    size = request.args.get("size", "M")
    complexity = int(request.args.get("complexity", 3))
    body_area = request.args.get("area", "brazo")
    
    result = estimate_session_time(style, size, complexity, body_area)
    return jsonify(result)

@app.route("/api/calculate-cost")
def api_cost():
    from calculators import calculate_cost
    time = float(request.args.get("time", 2.0))
    rate = float(request.args.get("rate", 100))
    bonus = float(request.args.get("bonus", 0))
    
    result = calculate_cost(time, rate, bonus)
    return jsonify(result)

@app.route("/api/practice-designs")
def api_practice_designs():
    from calculators import get_practice_designs
    result = get_practice_designs()
    return jsonify(result)


if __name__ == "__main__":
    # Ejecuta en puerto 5000 por defecto.
    app.run(debug=True, host="0.0.0.0", port=5000)
