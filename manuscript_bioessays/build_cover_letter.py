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
  "Non-enzymatic glycation damages proteins at exposed lysines throughout life, and the wide "
  "variation in susceptibility between proteins is usually explained by local sequence context or, "
  "implicitly, by selection for protection. Separately, work on constructive neutral evolution has "
  "shown that protein complexes accumulate interfaces through steps that are tolerated rather than "
  "favored, and that burial precedes the substitutions that entrench it. The contact between these "
  "two literatures appears underexplored, and making it yields a falsifiable proposal: because "
  "interfaces bury surface and glycation requires accessible surface, a lineage may inherit "
  "resistance to glycation from an assembly history unrelated to sugar. The manuscript derives five "
  "predictions, names four experimentally tractable systems, separates structural masking from its "
  "proposed evolutionary cause, and shows that the protection is better read as time gained than "
  "as damage avoided. I believe it suits BioEssays\u2019 cell and molecular biology, "
  "genetics and physiology readership, and extends constructive neutral evolution \u2014 a topic "
  "this journal has published on \u2014 from the informational domain into chemistry.")

p = P(); r = p.add_run("Related preprint. "); r.bold = True
p.add_run(
  "An earlier, related theoretical manuscript on neutral morphological masking in artificial-cell "
  "chiral scaffolds is available as a preprint (https://doi.org/10.5281/zenodo.22150664). The "
  "present manuscript substantially redevelops the concept in the context of naturally occurring "
  "protein complexes, evolutionary entrenchment, lysine accessibility and non-enzymatic glycation. "
  "It introduces distinct biological predictions and falsification criteria and does not rely on "
  "the earlier chiral-scaffold simulation. The preprint is disclosed here for editorial "
  "transparency.")

p = P(); r = p.add_run("Compliance with the rubric. "); r.bold = True
p.add_run("The hypothesis is stated in the abstract and again in the second section, and is supported "
          "by published data throughout. The manuscript contains 4,976 words of body text, 31 "
          "references, two figures, two tables and one box, within the Hypotheses limits of "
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
  "Arlin Stoltzfus, Institute for Bioscience and Biotechnology Research, Rockville, MD, USA "
  "— originator of constructive neutral evolution. (No institutional address is publicly "
  "listed; the Institute can forward.)",
  "Joseph W. Thornton, Departments of Ecology & Evolution and Human Genetics, University of "
  "Chicago, Chicago, IL, USA — joet1@uchicago.edu — ancestral sequence reconstruction and "
  "the entrenchment of molecular complexes.",
  "Michael Lynch, Biodesign Center for Mechanisms of Evolution, Arizona State University, "
  "Tempe, AZ, USA — mlynch11@asu.edu — non-adaptive origins of biological complexity.",
  "Joseph A. Marsh, MRC Human Genetics Unit, University of Edinburgh, Edinburgh, UK "
  "— joseph.marsh@ed.ac.uk — structure, assembly and evolution of protein complexes and "
  "their interfaces.",
  "Nessar Ahmed, Manchester Metropolitan University, Manchester, UK — n.ahmed@mmu.ac.uk "
  "— protein glycation and advanced glycation end-products in disease.",
):
    p = P(name); p.paragraph_format.left_indent = Inches(0.3); p.paragraph_format.space_after = Pt(3)

P("Thank you for considering the manuscript.")
P("")
P("Yours sincerely,\nLeon Sandler")
d.core_properties.author = "Leon Sandler"
d.save(os.path.join(HERE, "Sandler_NeutralMasking_BioEssays_CoverLetter.docx"))
print("ok")
