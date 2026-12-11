# -*- coding: utf-8 -*-
"""Cover letter for the BioEssays submission."""
import os
import docx
from docx.shared import Pt, Inches

HERE = os.path.dirname(os.path.abspath(__file__))
d = docx.Document()
st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(8)
for s in d.sections:
    s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(0.9)

P = d.add_paragraph
for line in ("Leon Sandler", "Independent Researcher", "Northbrook, Illinois, USA",
             "sandler.leon@gmail.com", "", "11 December 2026", ""):
    p = P(line); p.paragraph_format.space_after = Pt(0)
P("")
P("Dr. Emery Bresnick\nEditor-in-Chief, BioEssays")
P("")
P("Dear Dr. Bresnick,")

P("I am submitting the manuscript “Neutral morphological masking: could interface evolution bury "
  "lysines and slow protein glycation as a by-product?” for consideration as a Hypotheses article "
  "in the Insights & Perspectives section.")

p = P(); r = p.add_run("Why this is novel and timely. "); r.bold = True
p.add_run(
  "Non-enzymatic glycation is unavoidable chemistry that damages proteins at exposed lysines "
  "throughout life, and the large variation in susceptibility between proteins is usually explained "
  "by local sequence context or, implicitly, by selection for protection. Two decades of work on "
  "constructive neutral evolution have meanwhile shown that protein complexes accumulate interfaces "
  "through steps that are tolerated rather than favoured, and that burial precedes the substitutions "
  "that entrench it — most sharply in the hydrophobic-ratchet survey of multimer families "
  "published in 2020. These two literatures have never been connected. Connecting them yields a "
  "concrete, falsifiable proposal: because interfaces bury surface and glycation requires surface, a "
  "lineage can inherit resistance to glycation from an assembly history that had nothing to do with "
  "sugar. The hypothesis makes chemical robustness a spandrel rather than an adaptation, and it "
  "predicts that glycation sites are depleted at obligate interfaces, that resurrected monomeric "
  "ancestors glycate faster than their modern complexed descendants, and that the protection scales "
  "with buried area rather than with sequence context. Each prediction can be tested with reagents "
  "and datasets that already exist. I believe this will interest BioEssays’ cell and molecular "
  "biology, genetics and physiology readership because it reframes a familiar aging-related chemistry "
  "problem as a question about evolutionary history, and because it extends constructive neutral "
  "evolution — a topic this journal has published on — from the informational domain into "
  "chemistry.")

p = P(); r = p.add_run("Compliance with the rubric. "); r.bold = True
p.add_run("The hypothesis is stated in the abstract and again in the second section, and is supported "
          "by published data throughout. The manuscript contains 4,037 words of body text, 31 "
          "references, two figures, one table and one box, within the Hypotheses limits of "
          "4,000–5,000 words, 120 references and six display items. It includes an Introduction "
          "and Conclusions, is written in US English, and reference to unpublished work is confined to "
          "a single illustrative calculation (Box 1 and Figure 2) whose code and output are openly "
          "archived; that calculation is presented as a demonstration of the hypothesis’s internal "
          "logic, not as evidence for it. There was no previous communication with the editorial "
          "office about this manuscript.")

p = P(); r = p.add_run("Conflict of interest. "); r.bold = True
p.add_run("The author declares no conflict of interest. The work received no funding, and the "
          "manuscript has not been published and is not under consideration elsewhere.")

p = P(); r = p.add_run("Suggested arm’s-length reviewers. "); r.bold = True
p.add_run("None of the following has collaborated with me or has any connection to this work.")
for name in (
  "Arlin Stoltzfus, Institute for Bioscience and Biotechnology Research / NIST, Rockville, MD, USA "
  "— originator of constructive neutral evolution.",
  "Georg K. A. Hochberg, Max Planck Institute for Terrestrial Microbiology, Marburg, Germany "
  "— entrenchment of molecular complexes and interface evolution.",
  "Sergio A. Muñoz-Gómez, Dalhousie University, Halifax, Canada — contemporary "
  "assessment of constructive neutral evolution.",
  "Joseph A. Marsh, MRC Human Genetics Unit, University of Edinburgh, UK — structure and "
  "evolution of protein complexes and interfaces.",
  "Naila Ahmed, University of Warwick / Qatar University — quantitative mass-spectrometric "
  "analysis of protein glycation and advanced glycation end-products.",
):
    p = P(name); p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.space_after = Pt(3)

P("Thank you for considering the manuscript.")
P("")
P("Yours sincerely,\nLeon Sandler")
d.core_properties.author = "Leon Sandler"
d.save(os.path.join(HERE, "Sandler_NeutralMasking_BioEssays_CoverLetter.docx"))
print("ok")
