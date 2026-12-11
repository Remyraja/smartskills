#!/usr/bin/env python3
"""
Generateur docx pour posts LinkedIn (voix de l'auteur).
Usage : python3 generate_post.py post1.json [post2.json ...]
Chaque JSON doit contenir : date, angle, source_titre, source_url, post_texte,
commentaire, concept_visuel, prompt_image, save_path.
Champ optionnel : commentaires_amis = liste de {angle, texte} (commentaires fictifs
courts a faire poster par des amis pour amorcer la conversation).
"""
import json, sys
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def add_hyperlink(paragraph, url, text, color_hex="1c7dff"):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    c = OxmlElement("w:color"); c.set(qn("w:val"), color_hex); rPr.append(c)
    u = OxmlElement("w:u"); u.set(qn("w:val"), "single"); rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t"); t.text = text
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    new_run.append(t); hyperlink.append(new_run); paragraph._p.append(hyperlink)


def build(d):
    doc = Document()
    h = doc.add_heading("", 0)
    r = h.add_run("Post LinkedIn - " + d["date"])
    r.font.color.rgb = RGBColor(0xBA, 0x1A, 0x44); r.font.size = Pt(20)
    doc.add_paragraph("Date : " + d["date"])
    doc.add_paragraph("Angle : " + d["angle"])
    p = doc.add_paragraph("Source : ")
    url = d.get("source_url", "")
    if url and url.startswith("http"):
        add_hyperlink(p, url, d["source_titre"])
    else:
        p.add_run(d["source_titre"])
    doc.add_paragraph(""); doc.add_paragraph("-" * 60)
    h2 = doc.add_heading("POST LINKEDIN", level=2)
    h2.runs[0].font.color.rgb = RGBColor(0xBA, 0x1A, 0x44)
    doc.add_paragraph(d["post_texte"]); doc.add_paragraph("")
    h2b = doc.add_heading("COMMENTAIRE DE SUIVI", level=2)
    h2b.runs[0].font.color.rgb = RGBColor(0x1C, 0x7D, 0xFF)
    doc.add_paragraph(d["commentaire"]); doc.add_paragraph("")
    amis = d.get("commentaires_amis", [])
    if amis:
        h2f = doc.add_heading("COMMENTAIRES D'AMIS (a faire poster pour amorcer la conversation)", level=2)
        h2f.runs[0].font.color.rgb = RGBColor(0x88, 0x33, 0xFF)
        doc.add_paragraph(
            "Trois commentaires courts, sous trois angles differents. A transmettre a trois "
            "personnes differentes pour lancer le fil sous le post."
        )
        for i, c in enumerate(amis, 1):
            angle = c.get("angle", "")
            pa = doc.add_paragraph()
            run_a = pa.add_run("Commentaire " + str(i) + " - " + angle)
            run_a.bold = True
            run_a.font.color.rgb = RGBColor(0x88, 0x33, 0xFF)
            doc.add_paragraph(c.get("texte", ""))
        doc.add_paragraph("")
    h2c = doc.add_heading("CONCEPT VISUEL : " + d["concept_visuel"], level=2)
    h2c.runs[0].font.color.rgb = RGBColor(0xBA, 0x1A, 0x44)
    doc.add_heading("PROMPT IMAGE GPT IMAGE 2.0", level=3)
    doc.add_paragraph(d["prompt_image"])
    doc.add_paragraph(""); doc.add_paragraph("-" * 60)
    sig = d.get("signature", "")
    if sig:
        doc.add_paragraph().add_run(sig).font.color.rgb = RGBColor(0x38, 0x38, 0x38)
    doc.save(d["save_path"])
    print("OK:", d["save_path"])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: generate_post.py post1.json [post2.json ...]"); sys.exit(1)
    for path in sys.argv[1:]:
        with open(path, "r", encoding="utf-8") as f:
            build(json.load(f))
