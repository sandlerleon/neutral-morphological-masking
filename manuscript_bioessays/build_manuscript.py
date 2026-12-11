# -*- coding: utf-8 -*-
"""Build the BioEssays Hypotheses manuscript (Word) and its title page.

Citations are written in the text as ^[key] and numbered in order of first appearance,
matching the journal's numbered-bracket style over an APA-based reference list.
"""
import os, re
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, "..", "figures")

TITLE = ("Neutral morphological masking: could interface evolution bury lysines and slow "
         "protein glycation as a by-product?")
SUBTITLE = ("If complexes accumulate interfaces neutrally, chemical robustness may be inherited "
            "from assembly history rather than built by selection.")
AUTHOR = "Leon Sandler"
AFFIL = "Independent Researcher, Northbrook, Illinois, USA"
EMAIL = "sandler.leon@gmail.com"
ORCID = "0009-0007-4584-808X"

ABSTRACT = (
    "Non-enzymatic glycation damages proteins at accessible lysines, with susceptibility varying "
    "for reasons that local sequence only partly explains. I propose that some of this variation "
    "reflects evolutionary assembly history. Constructive neutral evolution can let protein "
    "complexes accumulate interfaces through individually tolerated changes that subsequently "
    "become entrenched. Such interfaces may bury reactive lysines, incidentally reducing their "
    "susceptibility to glycation without direct selection for chemical protection. The hypothesis "
    "predicts that interface burial explains variation in glycation beyond sequence context, that "
    "ancestral and modern assembly states may differ in susceptibility, and that dissociation "
    "increases glycation under matched structural conditions. A minimal illustrative model "
    "identifies the conditions under which incidental protection could become substantial, and a "
    "reactivity-weighted expression shows why protection is better read as time gained than as "
    "damage avoided. Structural masking and its neutral evolutionary origin are distinguished as "
    "independently testable propositions."
)

KEYWORDS = ("advanced glycation end-products, constructive neutral evolution, entrenchment, "
            "interface burial, molecular evolution, protein complexes, protein glycation")

ABBREV = ("AGE, advanced glycation end-product; CNE, constructive neutral evolution; "
          "HbA1c, hemoglobin A1c; SASA, solvent-accessible surface area.")

REFS = {
 "maillard": "Maillard, L.-C. (1912). Action des acides aminés sur les sucres: formation des mélanoïdines par voie méthodique. C. R. Acad. Sci., 154, 66–68.",
 "monnier": "Monnier, V. M., & Cerami, A. (1981). Nonenzymatic browning in vivo: A possible process for aging of long-lived proteins. Science, 211, 491–493. https://doi.org/10.1126/science.6779377",
 "vistoli": "Vistoli, G., De Maddis, D., Cipak, A., Zarkovic, N., Carini, M., & Aldini, G. (2013). Advanced glycoxidation and lipoxidation end products (AGEs and ALEs): An overview of their mechanisms of formation. Free Radic. Res., 47(sup1), 3–27. https://doi.org/10.3109/10715762.2013.815348",
 "khalifah": "Khalifah, R. G., Mott, J. D., Yang, S. X., Booth, A. A., Todd, P., & Hudson, B. G. (1996). Kinetics of nonenzymatic glycation of ribonuclease A leading to advanced glycation end products. Biochemistry, 35, 4645–4654. https://doi.org/10.1021/bi9525942",
 "johansen": "Johansen, M. B., Kiemer, L., & Brunak, S. (2006). Analysis and prediction of mammalian protein glycation. Glycobiology, 16, 844–853. https://doi.org/10.1093/glycob/cwl009",
 "venkatraman": "Venkatraman, J., Aggarwal, K., & Balaram, P. (2001). Helical peptide models for protein glycation: Proximity effects in catalysis of the Amadori rearrangement. Chem. Biol., 8, 611–625. https://doi.org/10.1016/S1074-5521(01)00036-9",
 "bunn": "Bunn, H. F., Haney, D. N., Kamin, S., Gabbay, K. H., & Gallop, P. M. (1976). The biosynthesis of human hemoglobin A1c: Slow glycosylation of hemoglobin in vivo. J. Clin. Invest., 57, 1652–1659. https://doi.org/10.1172/JCI108436",
 "iberg": "Iberg, N., & Flückiger, R. (1986). Nonenzymatic glycosylation of albumin in vivo: Identification of multiple glycosylated sites. J. Biol. Chem., 261, 13542–13545.",
 "thornalley": "Thornalley, P. J., Battah, S., Ahmed, N., Karachalias, N., Agalou, S., Babaei-Jadidi, R., & Dawnay, A. (2003). Quantitative screening of advanced glycation endproducts in cellular and extracellular proteins by tandem mass spectrometry. Biochem. J., 375, 581–592. https://doi.org/10.1042/BJ20030763",
 "zhang": "Zhang, Q., Ames, J. M., Smith, R. D., Baynes, J. W., & Metz, T. O. (2009). A perspective on the Maillard reaction and the analysis of protein glycation by mass spectrometry: Probing the pathogenesis of chronic disease. J. Proteome Res., 8, 754–769. https://doi.org/10.1021/pr800858h",
 "baynes": "Baynes, J. W. (2001). The role of AGEs in aging: Causation or correlation. Exp. Gerontol., 36, 1527–1537. https://doi.org/10.1016/S0531-5565(01)00138-3",
 "ahmed": "Ahmed, N. (2005). Advanced glycation endproducts: Role in pathology of diabetic complications. Diabetes Res. Clin. Pract., 67, 3–21. https://doi.org/10.1016/j.diabres.2004.09.004",
 "stoltzfus99": "Stoltzfus, A. (1999). On the possibility of constructive neutral evolution. J. Mol. Evol., 49, 169–181. https://doi.org/10.1007/PL00006540",
 "stoltzfus12": "Stoltzfus, A. (2012). Constructive neutral evolution: Exploring evolutionary theory's curious disconnect. Biol. Direct, 7, 35. https://doi.org/10.1186/1745-6150-7-35",
 "gray": "Gray, M. W., Lukeš, J., Archibald, J. M., Keeling, P. J., & Doolittle, W. F. (2010). Irremediable complexity? Science, 330, 920–921. https://doi.org/10.1126/science.1198594",
 "lukes": "Lukeš, J., Archibald, J. M., Keeling, P. J., Doolittle, W. F., & Gray, M. W. (2011). How a neutral evolutionary ratchet can build cellular complexity. IUBMB Life, 63, 528–537. https://doi.org/10.1002/iub.489",
 "munoz": "Muñoz-Gómez, S. A., Bilolikar, G., Wideman, J. G., & Geiler-Samerotte, K. (2021). Constructive neutral evolution 20 years later. J. Mol. Evol., 89, 172–182. https://doi.org/10.1007/s00239-021-09996-y",
 "speijer": "Speijer, D. (2011). Does constructive neutral evolution play an important role in the origin of cellular complexity? BioEssays, 33, 344–349. https://doi.org/10.1002/bies.201100010",
 "finnigan": "Finnigan, G. C., Hanson-Smith, V., Stevens, T. H., & Thornton, J. W. (2012). Evolution of increased complexity in a molecular machine. Nature, 481, 360–364. https://doi.org/10.1038/nature10724",
 "hochberg": "Hochberg, G. K. A., Liu, Y., Marklund, E. G., Metzger, B. P. H., Laganowsky, A., & Thornton, J. W. (2020). A hydrophobic ratchet entrenches molecular complexes. Nature, 588, 503–508. https://doi.org/10.1038/s41586-020-3021-2",
 "pillai": "Pillai, A. S., Chandler, S. A., Liu, Y., Signore, A. V., Cortez-Romero, C. R., Benesch, J. L. P., … Thornton, J. W. (2020). Origin of complexity in haemoglobin evolution. Nature, 581, 480–485. https://doi.org/10.1038/s41586-020-2292-y",
 "shah": "Shah, P., McCandlish, D. M., & Plotkin, J. B. (2015). Contingency and entrenchment in protein evolution under purifying selection. Proc. Natl. Acad. Sci. U.S.A., 112, E3226–E3235. https://doi.org/10.1073/pnas.1412933112",
 "gould": "Gould, S. J., & Lewontin, R. C. (1979). The spandrels of San Marco and the Panglossian paradigm: A critique of the adaptationist programme. Proc. R. Soc. B, 205, 581–598. https://doi.org/10.1098/rspb.1979.0086",
 "lynch": "Lynch, M. (2007). The frailty of adaptive hypotheses for the origins of organismal complexity. Proc. Natl. Acad. Sci. U.S.A., 104(suppl. 1), 8597–8604. https://doi.org/10.1073/pnas.0702207104",
 "mcshea": "McShea, D. W., & Brandon, R. N. (2010). Biology's first law: The tendency for diversity and complexity to increase in evolutionary systems. University of Chicago Press.",
 "jones": "Jones, S., & Thornton, J. M. (1996). Principles of protein–protein interactions. Proc. Natl. Acad. Sci. U.S.A., 93, 13–20. https://doi.org/10.1073/pnas.93.1.13",
 "loconte": "Lo Conte, L., Chothia, C., & Janin, J. (1999). The atomic structure of protein–protein recognition sites. J. Mol. Biol., 285, 2177–2198. https://doi.org/10.1006/jmbi.1998.2439",
 "chakrabarti": "Chakrabarti, P., & Janin, J. (2002). Dissecting protein–protein recognition sites. Proteins, 47, 334–343. https://doi.org/10.1002/prot.10085",
 "marsh": "Marsh, J. A., & Teichmann, S. A. (2015). Structure, dynamics, assembly, and evolution of protein complexes. Annu. Rev. Biochem., 84, 551–575. https://doi.org/10.1146/annurev-biochem-060614-034142",
 "levy08": "Levy, E. D., Boeri Erba, E., Robinson, C. V., & Teichmann, S. A. (2008). Assembly reflects evolution of protein complexes. Nature, 453, 1262–1265. https://doi.org/10.1038/nature06942",
 "choudhary": "Choudhary, C., Weinert, B. T., Wang, Y., Olsen, J. V., & Mann, M. (2014). The growing landscape of lysine acetylation links metabolism and cell signalling. Nat. Rev. Mol. Cell Biol., 15, 536–550. https://doi.org/10.1038/nrm3841",
}

# --------------------------------------------------------------------------------------- text
S = []          # (kind, text) ; kind: h1, p, fig, tab, box, caption

S += [("h1", "Introduction")]
S += [("p",
 "Proteins in a living cell are continually and unavoidably modified by chemistry they do not "
 "control. Reducing sugars react spontaneously with "
 "free amino groups — the ε-amino group of lysine and the α-amino group of the chain terminus — to "
 "give a Schiff base that rearranges into a stable Amadori product and, over longer times, into a "
 "heterogeneous family of advanced glycation end-products (AGEs).^[maillard,monnier,vistoli] The "
 "reaction needs no enzyme and no signal. It is the chemical background against which every "
 "intracellular and extracellular protein ages, and its products accumulate in proportion to how "
 "long a protein survives and how much sugar it meets.^[baynes,ahmed]")]
S += [("p",
 "What is striking about this background process is how unevenly it falls. Hemoglobin is glycated "
 "at a slow, well-behaved rate that makes HbA1c a clinical clock,^[bunn] while serum albumin "
 "carries several modified lysines of very different reactivity.^[iberg] Mass-spectrometric surveys "
 "of cellular and extracellular proteomes find AGE burdens that differ by orders of magnitude "
 "between proteins exposed to the same medium,^[thornalley,zhang] and within a single protein a few "
 "lysines are modified far faster than the rest.^[khalifah] Part of this is explained by chemistry "
 "that is local to the site: a lysine is more reactive when its neighbors include acidic residues "
 "that can catalyze the Amadori rearrangement, and models built on sequence context alone predict a "
 "useful fraction of known glycation sites.^[venkatraman,johansen] But local context is not the "
 "whole story, and the residual is usually attributed either to chance or, more quietly, to the "
 "idea that proteins which needed protection acquired it.")]
S += [("p",
 "That second idea deserves a harder look, because it is an adaptationist default of exactly the "
 "kind that evolutionary biology has learned to distrust.^[gould] Selection for resistance to a "
 "slow, untargeted chemical insult is weak: an individual modification imposes at most a small and "
 "often context-dependent cost, and the "
 "damage accrues over a protein's lifetime rather than in a single event. In small populations, "
 "weak selection of this kind is a poor engine of structural change.^[lynch] The alternative is that "
 "the protection, where it exists, was not built at all, but inherited from something else.")]
S += [("p",
 "Constructive neutral evolution (CNE) supplies a mechanism for exactly that kind of inheritance. "
 "In CNE, a complex arrangement accumulates because each step is tolerated rather than favored: a "
 "mutation that would otherwise be deleterious becomes neutral in the presence of a partner that "
 "suppresses its effect, after which both are locked in, because reverting either one re-exposes "
 "the original defect.^[stoltzfus99,gray,lukes] Two decades of work have made CNE the standard null "
 "hypothesis for molecular complexity rather than a curiosity,^[munoz,stoltzfus12,speijer] and it "
 "has been demonstrated experimentally. The ring stoichiometry of the fungal V-ATPase increased "
 "through duplication and complementary loss of binding interfaces, with no evidence of an adaptive "
 "gain.^[finnigan] Hemoglobin's tetrameric architecture arose through a small number of substitutions "
 "that were not selected for the cooperativity they ultimately permitted.^[pillai] Most directly, a "
 "survey of hundreds of multimer families showed that once a surface is buried in an interface, it "
 "accumulates hydrophobic substitutions that a solvent-exposed surface would not tolerate; the "
 "complex is then entrenched, because dissociating it would expose a surface that no longer folds "
 "well on its own.^[hochberg] Entrenchment of this kind is a general feature of protein evolution "
 "under purifying selection.^[shah]")]
S += [("p",
 "What appears to remain underexplored is the contact between these two literatures. Work on "
 "glycation asks "
 "which residues react and why, and answers in terms of accessibility, local catalysis and sugar "
 "concentration. Work on CNE asks how complexes acquire parts they cannot lose, and answers in "
 "terms of tolerated mutations and entrenchment. Neither asks what the accumulated structure does "
 "to the chemistry of the surface it removes.")]
S += [("p",
 "Put side by side, the two make a prediction. "
 "Interfaces bury surface. Glycation requires surface. If complexes accumulate interfaces for "
 "reasons that have nothing to do with sugar, then some of the lysines those interfaces bury were "
 "glycation sites, and the lineage acquires a chemical robustness nobody selected for and nothing "
 "can easily give back. I call this process neutral morphological masking, and this paper sets out "
 "the hypothesis, the published evidence that makes it plausible, a minimal calculation showing "
 "what it commits to quantitatively, and the experiments that would refute it.")]

S += [("h1", "The hypothesis")]
S += [("p",
 "Consider a protein that is part of a complex, and a mutation in one subunit that produces a "
 "structural protrusion at the interface. On its own the protrusion clashes, destabilizes the "
 "assembly and is purged. If, however, a complementary recess arises in the partner subunit — "
 "before, after or alongside it — the protrusion is accommodated and the pair is tolerated "
 "(Figure 1a, b). Nothing about this sequence requires either change to be beneficial. What it "
 "requires is only that the masked state be no worse than the ancestral one, and that the two "
 "changes together be harder to undo than to acquire, which is the defining asymmetry of a "
 "CNE ratchet.^[stoltzfus99,hochberg] The ordering is not free, however. A protrusion that is "
 "deleterious on its own is removed on the timescale of selection, so the complementary recess "
 "must either already be present in the partner, arise in the same genetic background, or arrive "
 "before the unmasked variant is eliminated. Pre-existing permissive variation is the least "
 "demanding of these and probably the common case. This is a real constraint on how often the "
 "process can run, and one a survey of interface histories would quantify.")]
S += [("p",
 "Each such event enlarges the interface, and enlarging an interface removes solvent-accessible "
 "surface area (SASA). Obligate interfaces are large: a typical pairwise interface buries of the "
 "order of 1,200–2,000 Å² per side, and larger ones are common in permanent assemblies.^[jones,loconte,"
 "chakrabarti] Interface cores are enriched in hydrophobic residues, but their peripheries are "
 "polar and charged, and lysine is well represented there.^[chakrabarti,marsh] Some fraction of the "
 "surface that an accumulating interface removes is therefore lysine surface, and a lysine buried in "
 "an interface is far less available to a sugar in solution (Figure 1c).")]
S += [("p",
 "The hypothesis is this: a measurable part of the variation in glycation susceptibility across the "
 "proteome is a by-product of interface accumulation that was never selected for chemical "
 "protection. Glycation resistance, on this view, is a spandrel in the strict sense — a structural "
 "consequence of an architecture adopted for other reasons, or for no reason at all.^[gould] It is "
 "inherited from assembly history rather than built, it is one-directional on the timescale over "
 "which the complex is entrenched, and it is predicted to be strongest in exactly the assemblies "
 "where CNE has been shown to operate: ancient, obligate, permanently associated complexes.^[levy08,"
 "finnigan,pillai]")]
S += [("fig", "Figure1_masking_schematic.png")]
S += [("caption",
 "Figure 1. Neutral morphological masking. a) A mutation in subunit A creates a protrusion that "
 "clashes with subunit B unless it is accommodated by a complementary structural change; "
 "unmasked it is disruptive and is purged. b) A "
 "complementary recess in B accommodates the protrusion. The pair is tolerated without being "
 "favored, the interface grows, and a lysine (K) that was solvent-exposed is buried with "
 "probability q. c) The arrangement is entrenched, because reverting either change re-exposes the "
 "clash. Lysines that remain exposed stay available to glucose (orange); burial reduces the "
 "accessibility, and hence the effective reactivity, of the other, although nothing selected "
 "it for protection.")]

S += [("h1", "Why glycation and interface burial could meet at the same residues")]
S += [("p",
 "The hypothesis needs three things to be true at once, and published data bear on each of them.")]
S += [("p",
 "First, glycation has to be sensitive to burial. The chemistry says it should be. The initial "
 "attack requires an unprotonated ε-amino group accessible to a free sugar in solution, and the "
 "Amadori rearrangement that fixes the adduct is catalyzed by neighboring groups that must also be "
 "positioned at the surface.^[venkatraman,khalifah] Predictors trained on known glycation sites find "
 "sequence context informative,^[johansen] which is a statement about the microenvironment, not a "
 "denial that the site must be reachable. A lysine buried in an obligate interface fails the first "
 "requirement outright. The same reasoning is already accepted for enzymatic lysine modification: "
 "acetylation, ubiquitination and the rest compete for exposed lysines, and interface burial is one "
 "of the standard explanations for why some lysines are never modified.^[choudhary]")]
S += [("p",
 "Second, interfaces have to accumulate without being selected for the surface they remove. This is "
 "the part that CNE research has already established, and the hydrophobic-ratchet result is the "
 "sharpest version of it: burial comes first, and the substitutions that entrench it follow, "
 "because they are only tolerable once the site is out of the solvent.^[hochberg] The direction of "
 "causation matters here. If protection came first and burial followed, the hypothesis would be "
 "an ordinary adaptive story. The CNE literature says the opposite order is the common one.^[gray,"
 "munoz,finnigan,pillai]")]
S += [("p",
 "Third, the two processes have to overlap in time and in the kinds of proteins involved. They do. "
 "Glycation matters most for proteins with long residence times — hemoglobin over the life of an "
 "erythrocyte, albumin over weeks, extracellular matrix and lens proteins over years.^[bunn,iberg,"
 "baynes] Obligate complexes are also enriched among long-lived, highly expressed proteins, and "
 "their interfaces are ancient.^[levy08,marsh] The populations of proteins in which an accumulated "
 "interface would matter chemically are the same populations in which interfaces accumulate.")]
S += [("p",
 "None of this is evidence that the effect is real. It is evidence that the two processes are not "
 "obviously incompatible, which is the most a hypothesis of this kind can claim before anyone has "
 "measured it. The gap in the argument is quantitative, and it has a name: the probability q that a "
 "newly formed interface contact buries a lysine that would otherwise have been glycated. Nothing "
 "in the published literature constrains q, and the next section shows why that single unknown "
 "decides whether the hypothesis is interesting or empty.")]

S += [("h1", "How large could the effect be?")]
S += [("p",
 "Before any experiment, it is worth knowing what size of effect the hypothesis can possibly "
 "deliver, because the significance of a small change depends on how long the protein lives and how "
 "much damage accumulates over that time. Write r_i for the intrinsic glycation susceptibility of "
 "lysine i in the free subunit, and a_i for the relative accessibility of that same lysine once the "
 "complex has formed, with a_i = 1 for an unaffected site and a_i = 0 for one that is completely "
 "buried. Summing over the N potentially reactive lysines, the fractional reduction in glycation "
 "rate attributable to assembly is")]
S += [("eq", "P = 1 \u2212 (\u03a3 r_i a_i) / (\u03a3 r_i)")]
S += [("p",
 "Two features of this expression matter, and both are lost if the effect is estimated from buried "
 "area alone. Protection is weighted by reactivity rather than by surface: burying an unreactive "
 "lysine changes nothing, whereas burying a single hotspot can move P substantially. Since glycation "
 "rates differ by more than an order of magnitude between lysines in the same protein,^[khalifah,"
 "iberg] which sites an interface happens to cover matters more than how much surface it removes, "
 "and a fraction-of-surface-buried argument would overstate the protection in some proteins and "
 "understate it in others. Accessibility is also not the only determinant of reactivity. The local "
 "electrostatic environment that catalyzes the Amadori rearrangement can itself change on assembly, "
 "even at sites where a_i remains close to one,^[venkatraman,johansen] so a_i is best read as a "
 "first approximation to an effective quantity rather than a purely geometric one.")]
S += [("p",
 "Both terms are obtainable without new experiments. Relative accessibilities follow from structures "
 "of the complex and of the isolated subunit, and interface areas and compositions are well "
 "characterized in aggregate: obligate interfaces are substantially larger than transient ones, a "
 "single subunit in a permanent assembly may contribute several of them, and interface cores and "
 "rims differ systematically in how much lysine they carry.^[jones,loconte,chakrabarti,marsh] "
 "Intrinsic susceptibilities can be approximated from sequence-context predictors^[johansen] or, "
 "better, taken from the catalogs of experimentally observed glycation sites that already "
 "exist.^[thornalley,zhang] What nobody has done is to intersect the two. That intersection is the "
 "whole hypothesis, and computing it is the first thing I would ask anyone to do with it.")]

S += [("p",
 "P is a statement about a rate constant, and it is worth being explicit about what that buys, "
 "because the answer is not what one might assume. Writing D for the effective rate at which "
 "damaged protein leaves the pool, the damaged fraction settles at k\u00b7G/(k\u00b7G + D), so a "
 "protection P reduces damage at steady state by the full factor P only while k\u00b7G is small "
 "compared with D. In a protein already close to saturation the same P buys almost nothing, since "
 "the damaged fraction has nowhere left to rise. For a long-lived protein with no effective "
 "clearance the informative readout is not damage at a fixed time but the time taken to reach a "
 "given level of damage, and that time stretches by 1/(1 \u2212 P) whatever level is chosen: a 20% "
 "reduction in the rate constant buys 25% more time, a 34% reduction buys 52% more. Two "
 "consequences follow, and both run against the intuitive reading. The effect should be clearest "
 "in proteins carrying an intermediate damage burden rather than in the most heavily modified "
 "ones, and a survey that compares glycation at a single time point will understate the "
 "protection precisely where the chemistry matters most. Protection of this kind is better "
 "described as time gained than as damage avoided.")]

S += [("h1", "What the hypothesis commits to: a minimal calculation")]
S += [("p",
 "To see what the proposal actually asserts, it helps to write down the simplest system that "
 "embodies it and let it run (Box 1). Lineages accumulate masked interface contacts by the rule "
 "sketched in Figure 1: a protrusion arises rarely, is masked with some probability and otherwise "
 "purged, and a masked contact is lost only if both changes revert, which is rare. Each new contact "
 "buries a still-exposed lysine with probability q. The glycation rate constant is nothing more "
 "than a readout of how many lysines remain exposed. No term anywhere rewards a low rate.")]
S += [("box", None)]
S += [("p",
 "Figure 2 shows the outcome. Contacts accumulate with the ratchet-like trajectory the mechanism "
 "predicts: gains outnumber losses roughly two to one in this parameterization, and no lineage "
 "returns to its ancestral state (Figure 2a). The glycation rate constant falls — but only as fast "
 "as q allows (Figure 2b). At q = 0, when interfaces grow but never happen to cover a glycation "
 "site, the rate constant does not move at all; at q = 0.1 it falls by about 13% over 1,000 "
 "generations, at q = 0.3 by about 34%, and at q = 0.6 by about 69%. Exposed to an identical "
 "glucose challenge, lineages that have accumulated interfaces lose a smaller fraction of their "
 "protein to damage than their own ancestors do (Figure 2c), despite never having been selected for "
 "that outcome.")]
S += [("fig", "Figure2_masking_model.png")]
S += [("caption",
 "Figure 2. Masking accumulates one way; protection follows only if interfaces happen to cover "
 "glycation sites. 300 independent lineages, 1,000 generations, parameters in Box 1. a) Masked "
 "interface contacts, C, for eight example lineages (grey) and the population mean (blue). "
 "b) Mean glycation rate constant relative to the ancestral value, for four values of the burial "
 "probability q; at q = 0 there is no protection at all. c) Damage after an identical glucose "
 "challenge applied to the ancestral state, to generation 200 and to generation 1,000 at q = 0.3. "
 "The calculation illustrates the logic of the hypothesis and is not evidence for it.")]
S += [("p",
 "This calculation proves nothing about proteins. Its value is that it makes the hypothesis "
 "falsifiable in a specific place. The whole claim rests on q being materially greater than zero in "
 "real complexes, and q is estimable: it is the probability that a newly formed interface contact "
 "buries a lysine carrying the sequence context of a glycation site, which follows from the lysine "
 "content of interface cores together with the reactivity of the particular sites they cover. If a "
 "structural survey returns a q indistinguishable from what burial of an average patch of surface "
 "would give — that is, if interfaces bury reactive lysines no more and no less than chance, and "
 "the resulting protection is negligible — the strong form of the hypothesis fails and the weak "
 "form is uninteresting even where it is technically true. The model also shows "
 "that the effect saturates, because the pool of exposed lysines shrinks, so the prediction is of a "
 "bounded, early-acting protection rather than an unlimited one.")]

S += [("h1", "Predictions, and what would refute them")]
S += [("p",
 "The hypothesis generates predictions that can distinguish structural masking from competing "
 "explanations, although no single observation establishes a neutral evolutionary origin. Table 1 "
 "lists five predictions and their corresponding tests. Interface burial should explain variation "
 "in glycation susceptibility beyond sequence context; incidental protection may arise without "
 "historical selection for glycation resistance; and dissociation should increase susceptibility "
 "when folding state and chemical conditions are controlled. Together these provide a framework "
 "for evaluating the structural mechanism and its proposed evolutionary history separately.")]
S += [("tab", None)]
S += [("p",
 "The second prediction is the decisive one, because it fixes the order of events. Ancestral "
 "sequence reconstruction has already been used to resurrect the monomeric ancestors of obligate "
 "complexes and to show that their interfaces were entrenched by substitutions that followed "
 "burial.^[finnigan,hochberg,pillai] Those same reconstructed proteins can be glycated in vitro "
 "under matched conditions. If the modern complex resists glycation relative to its reconstructed "
 "monomeric ancestor, and the difference disappears when the modern complex is dissociated, the "
 "protection is a property of the assembly, acquired at the time the assembly was. If the "
 "reconstructed ancestor is already resistant, it was not.")]

S += [("p",
 "It is worth separating two strengths of the claim, because they fail independently. The weak "
 "form says only that interfaces accumulating for reasons unrelated to sugar will sometimes cover "
 "reactive lysines, and that the resulting protection is incidental. Random burial suffices for "
 "this, and the effect is real whether or not interfaces favor glycation hotspots. The strong form "
 "says that the sites interfaces bury are systematically more reactive than average, because the "
 "charged, polar microenvironments that catalyze the Amadori rearrangement^[venkatraman,johansen] "
 "are also over-represented at interface rims.^[chakrabarti] The strong form is the more "
 "interesting and the easier to refute; the weak form can survive its refutation. Table 2 "
 "separates what is already established from what is proposed here.")]
S += [("tab2", None)]

S += [("p",
 "It is also worth fixing in advance what would count as a negative result, since a survey too "
 "small to see the effect cannot distinguish its absence from its own lack of power. Suppose a "
 "fraction \u03c0 of annotated glycation sites would fall in interface-buried positions under the "
 "null, and the hypothesis depletes that fraction by P. Detecting the depletion at conventional "
 "thresholds \u2014 5% two-sided, 80% power \u2014 then takes on the order of 560 mapped sites at "
 "\u03c0 = 0.25 and P = 0.2, rising to roughly 2,300 for a 10% depletion and falling to about 190 "
 "for the 34% depletion the illustrative model produces at q = 0.3. Whether the published "
 "catalogs of experimentally identified glycation sites^[thornalley,zhang] already reach those "
 "numbers for a given proteome is the first thing to check, and it decides which form of the "
 "hypothesis is testable today: a depletion of a few percent would not be resolvable with "
 "anything now available, and claiming otherwise from a null result would be an error of power, "
 "not of biology. Two qualifications attach to these numbers. They assume independent "
 "observations and a known null proportion, whereas lysines cluster within proteins, orthologs "
 "are phylogenetically non-independent and the baseline proportion is itself estimated, all of "
 "which raise the requirement. And the depletion of observed glycation sites is not numerically "
 "the same quantity as the reduction P in the rate constant: site catalogs record whether a "
 "modification was detected at all, not how fast it accumulated, so the two coincide only under "
 "assumptions about detection thresholds that should be stated.")]

S += [("h1", "Four systems where the test is already feasible")]
S += [("p",
 "The hypothesis does not need a new model organism. Four systems already carry the reagents it "
 "requires.")]
S += [("p",
 "The fungal V-ATPase proton-pump ring is the cleanest case of a complex whose stoichiometry "
 "increased without an adaptive gain, and both the modern ring and its reconstructed ancestral "
 "subunits have been expressed and assembled.^[finnigan] Because the change is known to be "
 "neutral with respect to function, a difference in glycation between ancestral and modern subunits "
 "would be consistent with incidental protection, although an adaptive explanation could not be "
 "excluded on that basis alone. The system is the closest "
 "thing available to a controlled experiment on the hypothesis.")]
S += [("p",
 "Hemoglobin is the most informative case precisely because it looks like a counterexample. Its "
 "tetrameric architecture arose through a handful of substitutions that were not selected for "
 "cooperativity, and monomeric ancestors have been resurrected.^[pillai] But the clinically "
 "measured adduct, HbA1c, forms on the N-terminal valine of the β-chain rather than on a "
 "lysine,^[bunn] and the chain termini are not buried by the α1β1 interface in the way the "
 "hypothesis describes. Hemoglobin therefore predicts a dissociation: the lysine-derived AGEs "
 "should differ between ancestral and modern forms while the N-terminal adduct does not. A "
 "mechanism that produced a uniform shift across all sites would be some other mechanism, most "
 "likely a difference in stability or in sugar access, and finding one would be informative in "
 "itself.")]
S += [("p",
 "The multimer families surveyed for the hydrophobic ratchet are the natural source of a "
 "proteome-scale test, because for those families the burial-then-substitution order has already "
 "been established and the buried positions are annotated.^[hochberg] Asking whether glycation "
 "sites are depleted among those positions is a bioinformatic exercise over data that exist.")]
S += [("p",
 "Finally, serum albumin is the control the hypothesis needs. It is monomeric, it is long-lived "
 "and its principal glycation sites have been mapped.^[iberg] Its exposure is not identical to "
 "hemoglobin’s: albumin meets plasma glucose directly, whereas hemoglobin sees the "
 "intracellular concentration of the erythrocyte, and the two differ in absolute level and in "
 "how fast they track a change. The comparison is therefore between proteins facing the same "
 "glycemic regime through different compartments, so the contrast is qualitative rather than a "
 "matched pair. If interface burial is doing the work claimed here, a protein with no obligate "
 "interface should show no such protection, and albumin's well-documented susceptibility is "
 "consistent with that — though consistency with a single case is the weakest possible evidence, "
 "and is offered here only to show that the hypothesis is not immediately contradicted by the "
 "best-characterized glycated proteins.")]

S += [("h1", "Competing explanations and limitations")]
S += [("p",
 "A hypothesis built on a coincidence between two independent processes has to survive the "
 "possibility that the coincidence is doing no work. Three alternatives deserve to be stated "
 "before the evidence is gathered rather than after.")]
S += [("p",
 "The most serious competing explanation is the straightforward one: that long-lived proteins facing "
 "sugar were selected to hide their vulnerable lysines, and interface burial is how selection did "
 "it. Evolutionary timing helps to distinguish the two, but establishing a neutral origin "
 "additionally requires weighing the fitness consequences of the intermediate states and the "
 "plausibility of alternative selective pressures, which is why the ancestral reconstruction "
 "test carries weight without carrying the whole argument. A second confound is stability. "
 "Complexes are "
 "generally more stable than their isolated subunits, and a more stable protein spends less time "
 "partly unfolded, which exposes residues that are buried in the native state. Any measured "
 "protection must therefore be apportioned between burial in the folded state and reduced "
 "excursions away from it; chemical denaturant titration at matched fraction-folded would separate "
 "the two.")]
S += [("p",
 "A third possibility is that the association runs through expression level rather than through "
 "either selection or drift. Abundant proteins are under pressure to avoid spurious interactions, "
 "which shapes their surfaces, and abundant proteins are also the ones most often found in obligate "
 "complexes and most often detected in glycation surveys.^[levy08,zhang] An apparent depletion of "
 "glycation sites at interfaces could then be an artifact of what mass spectrometry sees. The "
 "remedy is mundane but essential: any survey must control for abundance and for detection "
 "sensitivity, and must treat lysines within a single protein — some buried, some not — as the unit "
 "of comparison, rather than comparing whole proteins to each other.")]
S += [("p",
 "It is also worth stating plainly that structural protection and its evolutionary origin are "
 "separate hypotheses, and that this paper argues for both. Showing that assembly reduces lysine "
 "accessibility and slows glycation would establish morphological masking; it would say nothing "
 "about whether constructive neutral evolution was its historical cause. Evidence for a neutral "
 "origin needs more: the order in which interface contacts formed, the functional consequences of "
 "the intermediate states, and an assessment of which adaptive explanations remain compatible with "
 "the same end point. Ancestral reconstruction addresses the first of these and bears on the "
 "second, but cannot by itself exclude selection. A reader who accepts the masking and rejects the "
 "neutral origin has rejected half of what is proposed here, and the half they keep is still a "
 "claim about protein chemistry worth testing.")]
S += [("p",
 "Three further limitations are specific to the mechanism. Burial is not binary: residues at "
 "interface rims remain partly accessible,^[chakrabarti] and partial burial could in principle "
 "increase reactivity rather than reduce it, by perturbing the local pKa of a lysine towards the "
 "unprotonated, reactive form. The sign of that effect is not known, and the hypothesis would be "
 "weakened considerably if rim lysines turned out to be glycation hotspots. Second, not all "
 "clinically important glycation happens on lysine: the best-studied adduct, HbA1c, forms on the "
 "N-terminal valine of the β-chain,^[bunn] which the mechanism does not protect, and dicarbonyls "
 "such as methylglyoxal attack arginine.^[thornalley,vistoli] The hypothesis is about one channel of "
 "damage, not all of them. Third, and most simply, q may be small. The calculation above was built "
 "precisely so that this possibility is visible rather than hidden.")]
S += [("p",
 "It is also worth being clear about what the hypothesis does not require. It does not require CNE "
 "to be the only route to complexity, nor that any particular complex arose neutrally; a complex "
 "assembled under selection buries lysines just as effectively. What CNE supplies is a reason to "
 "expect interface accumulation to be common, directional and unrelated to the chemistry it "
 "incidentally governs — the same argument that underlies the broader claim that complexity tends "
 "to accumulate in the absence of a force opposing it.^[mcshea,lynch]")]

S += [("h1", "Where this sits in neutral-evolution theory")]
S += [("p",
 "Constructive neutral evolution was formulated to explain features of information processing: "
 "editing systems that correct mutations their own presence made tolerable, spliceosomal machinery "
 "with more parts than the reaction needs, complexes whose subunits are individually "
 "dispensable.^[stoltzfus99,gray,lukes,munoz] Its logic, though, is not specific to information. "
 "It requires only a mutation that is harmful alone, a partner that suppresses the harm, and an "
 "asymmetry that makes the suppressed state easier to reach than to leave. Everything downstream of "
 "that — the increase in complexity, the entrenchment, the appearance of design — follows from the "
 "asymmetry rather than from what the complex happens to do.")]
S += [("p",
 "Read that way, the present proposal is CNE applied to a physical rather than a functional "
 "consequence. The protection is not a function the complex performs; it is a property the complex "
 "has, in the way that a wall has a shadow. This is also what distinguishes it from the broader "
 "claim that complexity accumulates whenever nothing opposes it,^[mcshea] which says that "
 "interfaces should grow but is silent about what growing interfaces do to surface chemistry. The "
 "specific prediction here comes from the conjunction: a directional structural process, and a "
 "chemical process that depends on exactly the resource the structural process consumes.")]
S += [("p",
 "There is an uncomfortable corollary. If a neutral ratchet can hand a lineage a chemical property "
 "it never selected, then observing that property and inferring a function for it is a mistake of "
 "the kind the spandrel argument was written to warn against.^[gould] Weak, chronic selective "
 "pressures — of which glycation is a textbook example, since each adduct is individually almost "
 "harmless — are precisely where an adaptive explanation is least defensible and most tempting, "
 "because effective population sizes in most multicellular lineages are too small for selection to "
 "act reliably at that strength.^[lynch] The null hypothesis for any apparent chemical robustness "
 "should therefore be that it was inherited, and the burden should fall on the adaptive account to "
 "show otherwise. That is an unusual place to put the burden, and it is the part of this proposal "
 "most likely to be contested.")]

S += [("h1", "Why it would matter")]
S += [("p",
 "If the hypothesis survives its tests, three things follow. For the biology of aging, part of the "
 "variation in AGE burden across the proteome would be explained by phylogeny rather than by "
 "function, which would make a protein's assembly history a covariate worth including when "
 "glycation markers are compared across proteins or species.^[baynes,zhang] For protein engineering, "
 "it suggests a design route that is not sequence-based: an engineered obligate interface placed "
 "over a reactive lysine should slow its modification, and the minimal calculation gives the "
 "expected size of the effect as a function of how many sites can be covered. For evolutionary "
 "theory, it extends CNE from the informational domain, where it was formulated, into chemistry. "
 "The existing examples of constructive neutral evolution concern what a complex does — which "
 "subunits are required, which functions have been distributed across them.^[gray,munoz,finnigan] "
 "This hypothesis concerns what a complex is made of and how it ages, and if a neutral ratchet can "
 "hand a lineage a chemical property it never selected, the same logic should apply to every other "
 "surface-dependent reaction a protein undergoes.")]

S += [("p",
 "There is a practical corollary for how glycation data are reported. Surveys currently list "
 "modified sites per protein, and proteins are compared with one another.^[thornalley,zhang] If "
 "quaternary structure governs which lysines are available at all, then the informative "
 "denominator is not the protein but the exposed lysine, and two proteins with identical sequences "
 "but different assembly states should be expected to give different answers. Recomputing existing "
 "catalogs on that basis would cost nothing and would test the hypothesis as a side effect.")]
S += [("h1", "Conclusions")]
S += [("p",
 "No organism has ever been able to switch off non-enzymatic glycation, and why some proteins "
 "suffer it less than others has been answered mainly in terms of local chemistry. I have argued that an evolutionary answer is "
 "also available, and needs no selection. Protein complexes accumulate interfaces through "
 "individually tolerated steps, and that accumulation is hard to reverse once complementary "
 "changes lock it in. Every interface removes "
 "solvent-accessible surface, and some of it carries lysines that sugars would otherwise have "
 "found. A lineage can therefore inherit resistance to glycation from an assembly "
 "history that had nothing to do with sugar at all. What it gains is time, not immunity: a "
 "reduction in rate that looks negligible in a snapshot stretches the interval before any given "
 "level of damage is reached.")]
S += [("p",
 "The proposal is deliberately narrow. In the illustrative model one quantity decides "
 "everything: how often a growing interface happens to bury a glycation site. In a real protein "
 "it sets only the opportunity: what follows depends also on how reactive the covered sites "
 "are, how completely they are buried, and how long the protein lives. If the opportunity is near zero the idea is empty, and a structural survey of existing complexes can settle it without new experiments. If "
 "it is not, the decisive test already exists wherever ancestral proteins are reconstructed: "
 "compare the glycation kinetics of a resurrected monomeric ancestor, its modern entrenched "
 "descendant, and that descendant pulled apart. Either the protection "
 "arrived when the complex did, or it did not.")]
S += [("p",
 "More broadly, chemical robustness deserves the same skepticism evolutionary biology now "
 "applies to complexity itself. Where a protein appears well defended, the first question "
 "should not be what the defense is for, but whether anything had to build it.")]

BOX_TITLE = "Box 1. The minimal model"
BOX = [
 "Each of 300 lineages begins with 12 solvent-exposed reactive lysines and no masked interface "
 "contacts, and is followed for 1,000 generations. Per generation and per lineage:",
 "\u2022 a protrusion-generating mutation arises with probability p_mut = 0.06. Unmasked, the "
 "protrusion is structurally disruptive and is purged; it becomes selectively neutral only once it "
 "is masked, which happens with probability p_mask = 0.55 and adds one contact;",
 "\u2022 each newly formed contact buries a still-exposed reactive lysine with probability q "
 "(0, 0.1, 0.3 or 0.6);",
 "\u2022 each existing contact is lost with probability p_loss = 0.002, which requires both the "
 "protrusion and its complementary recess to revert, and re-exposes the lysine it had buried.",
 "The glycation rate constant is a readout, never a target: k_glyc = k_0 \u00d7 (exposed reactive "
 "lysines)/12. Under a glucose challenge G the damaged fraction follows dI/dt = k_glyc\u00b7G\u00b7"
 "(1 \u2212 I) \u2212 D\u00b7I with I(0) = 0, G = 2.5 and an effective damage clearance rate "
 "D = 0.35, which stands for turnover and any other route by which damaged protein leaves the pool "
 "rather than for a specific repair pathway.",
 "Two things are imposed rather than derived. The small value of p_loss relative to p_mask\u00b7p_mut "
 "is what makes the process a ratchet, and q is defined per newly formed contact, which is not the "
 "same quantity as the fraction of interface-buried residues that are reactive lysines; the two "
 "coincide only if each contact buries one residue. All values are illustrative and are not fitted "
 "to any measurement. Code and outputs are archived (see Data availability).",
]

TABLE = [
 ("Prediction", "Test", "Result that would refute it"),
 ("1. Interface burial predicts reduced modification, after controlling for intrinsic reactivity, "
  "abundance and detection bias. Accessibility is the mediator being tested, not a covariate to "
  "be adjusted away.",
  "Map experimentally determined glycation sites onto structures of obligate homo- and heteromers "
  "and onto monomeric orthologs, comparing buried and exposed lysines within the same protein and "
  "matching for sequence-context reactivity, abundance and detection sensitivity.",
  "Buried and exposed lysines are modified at indistinguishable rates once those covariates are "
  "accounted for."),
 ("2. Protection can arise without historical selection for glycation resistance.",
  "Glycate resurrected monomeric ancestors of complexes whose assembly is independently known to "
  "have been functionally neutral, and their modern descendants, under matched conditions.",
  "Resistance appears only in lineages with a plausible history of glycemic stress, or ancestors "
  "are already as resistant as their descendants."),
 ("3. Interface burial explains variation beyond sequence context.",
  "Regress per-lysine glycation rate on \u0394SASA and on a sequence-context predictor score; "
  "compare explanatory power and the increment from adding burial.",
  "\u0394SASA adds no explanatory power once sequence context is accounted for."),
 ("4. Incidental protection can occur in lineages with no evidence of historical selection for "
  "glycation resistance.",
  "Compare orthologous complexes across lineages differing in circulating sugar concentration and "
  "lifespan, controlling for phylogenetic non-independence, and ask whether protection is present "
  "where selection for resistance is implausible.",
  "Protection is found only where selection for glycation resistance is plausible. A correlation "
  "with glycemic exposure on its own favors an adaptive account without excluding incidental "
  "protection."),
 ("5. Dissociation increases susceptibility under matched structural conditions.",
  "Measure glycation of the same protein assembled and dissociated at matched fraction-folded, "
  "using interface mutants in preference to denaturant.",
  "Dissociated subunits remain as resistant as the assembled complex, placing the protection in "
  "the sequence rather than the quaternary structure."),
]

TABLE2 = [
 ("Statement", "Evidence status"),
 ("Protein interfaces can become evolutionarily entrenched.", "Published evidence"),
 ("Lysine accessibility influences glycation.", "Published biochemical evidence"),
 ("Complex formation buries lysines.", "Established structural principle"),
 ("Neutral interface accumulation reduces glycation.", "Proposed hypothesis"),
 ("Chemical robustness can be inherited as a non-adaptive by-product.",
  "Proposed evolutionary interpretation"),
 ("Protection is better read as time gained than as damage avoided.",
  "Derived from the hypothesis"),
 ("The mechanism materially affects protein aging.", "Untested implication"),
]


# --------------------------------------------------------------------------------- rendering
order, numbers = [], {}
def cite_number(key):
    if key not in numbers:
        order.append(key); numbers[key] = len(order)
    return numbers[key]

CITE = re.compile(r"\^\[([a-z0-9_,]+)\]")

SUB = re.compile(r"\b([rakpDGI])_(i|glyc|mut|mask|loss|0)\b")

def plain(par, text, size=None, italic=False):
    """Add text, turning x_sub into a real subscript."""
    pos = 0
    for m in SUB.finditer(text):
        r = par.add_run(text[pos:m.start()])
        if size: r.font.size = size
        if italic: r.italic = True
        r = par.add_run(m.group(1)); r.italic = True
        if size: r.font.size = size
        r = par.add_run(m.group(2)); r.font.subscript = True
        if size: r.font.size = size
        pos = m.end()
    r = par.add_run(text[pos:])
    if size: r.font.size = size
    if italic: r.italic = True

def add_text(par, text):
    pos = 0
    for m in CITE.finditer(text):
        plain(par, text[pos:m.start()])
        nums = [cite_number(k) for k in m.group(1).split(",")]
        nums.sort()
        groups, start, prev = [], nums[0], nums[0]
        for n in nums[1:] + [None]:
            if n != prev + 1:
                groups.append(str(start) if start == prev else f"{start}–{prev}")
                start = n
            prev = n if n is not None else prev
        r = par.add_run("[" + ",".join(groups) + "]"); r.font.superscript = True
        pos = m.end()
    plain(par, text[pos:])

def build(doc, with_front):
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    st.paragraph_format.space_after = Pt(6); st.paragraph_format.line_spacing = 2.0
    for s in doc.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)

    def head(t, size=13):
        p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4); p.paragraph_format.line_spacing = 1.2
        r = p.add_run(t); r.bold = True; r.font.size = Pt(size); return p

    if with_front:
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.3
        r = p.add_run(TITLE); r.bold = True; r.font.size = Pt(15)
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.3
        r = p.add_run(SUBTITLE); r.italic = True; r.font.size = Pt(12)
        for t in (AUTHOR, AFFIL, f"Correspondence: {EMAIL} · ORCID {ORCID}"):
            q = doc.add_paragraph(t); q.paragraph_format.line_spacing = 1.2; q.paragraph_format.space_after = Pt(2)
        head("Abstract"); a = doc.add_paragraph(ABSTRACT)
        head("Keywords", 12); doc.add_paragraph(KEYWORDS)
        head("Abbreviations", 12); doc.add_paragraph(ABBREV)

    for kind, text in S:
        if kind == "h1":
            head(text)
        elif kind == "p":
            add_text(doc.add_paragraph(), text)
        elif kind == "eq":
            q = doc.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
            q.paragraph_format.line_spacing = 1.3
            q.paragraph_format.space_before = Pt(4); q.paragraph_format.space_after = Pt(6)
            plain(q, text)
        elif kind == "tab2":
            q = doc.add_paragraph(); q.paragraph_format.line_spacing = 1.3
            r = q.add_run("Table 2. What is already established, and what this paper proposes.")
            r.italic = True; r.font.size = Pt(10)
            t = doc.add_table(rows=0, cols=2); t.style = "Table Grid"
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for i, row in enumerate(TABLE2):
                for c, v in zip(t.add_row().cells, row):
                    c.text = ""
                    par = c.paragraphs[0]; par.paragraph_format.line_spacing = 1.0
                    par.paragraph_format.space_after = Pt(2)
                    rr = par.add_run(v); rr.font.size = Pt(9.5); rr.bold = (i == 0)
            for w, col in zip((Inches(3.9), Inches(2.3)), t.columns):
                for c in col.cells:
                    c.width = w
        elif kind == "caption":
            p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.3
            r = p.add_run(text); r.font.size = Pt(10); r.italic = True
        elif kind == "fig":
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run().add_picture(os.path.join(FIGS, text), width=Inches(6.2))
        elif kind == "box":
            head(BOX_TITLE, 12)
            for line in BOX:
                q = doc.add_paragraph(); q.paragraph_format.line_spacing = 1.3
                q.paragraph_format.left_indent = Inches(0.3); q.paragraph_format.space_after = Pt(3)
                plain(q, line, size=Pt(10.5))
        elif kind == "tab":
            p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.3
            r = p.add_run("Table 1. Predictions of the neutral-masking hypothesis and the observations "
                          "that would refute them."); r.italic = True; r.font.size = Pt(10)
            t = doc.add_table(rows=0, cols=3); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for i, row in enumerate(TABLE):
                cells = t.add_row().cells
                for c, v in zip(cells, row):
                    c.text = ""
                    par = c.paragraphs[0]; par.paragraph_format.line_spacing = 1.0
                    par.paragraph_format.space_after = Pt(2)
                    rr = par.add_run(v); rr.font.size = Pt(9.5); rr.bold = (i == 0)
            for w, col in zip((Inches(1.7), Inches(2.3), Inches(2.2)), t.columns):
                for c in col.cells:
                    c.width = w

    head("Acknowledgements")
    doc.add_paragraph("None.")
    head("Conflict of interest")
    doc.add_paragraph("The author declares no conflict of interest.")
    head("Funding")
    doc.add_paragraph("This research received no specific grant from any funding agency in the public, "
                      "commercial, or not-for-profit sectors.")
    head("Data availability")
    doc.add_paragraph("The code that produces Figure 2 and Box 1, together with its numerical output, "
                      "is openly available at https://github.com/sandlerleon/neutral-morphological-masking "
                      "(MIT license) and archived at https://doi.org/10.5281/zenodo.25106493 (release "
                      "v1.0.1). No new experimental data were "
                      "generated.")
    head("Declaration of generative AI")
    doc.add_paragraph("During the preparation of this work the author used a large language model "
                      "(Claude, Anthropic) to draft and edit text, to write the simulation code, and to "
                      "check reference details. The author reviewed and edited the output and takes full "
                      "responsibility for the content of the publication.")
    head("References")
    for i, key in enumerate(order, 1):
        p = doc.add_paragraph(); p.paragraph_format.line_spacing = 1.3
        p.paragraph_format.left_indent = Inches(0.35); p.paragraph_format.first_line_indent = Inches(-0.35)
        r = p.add_run(f"{i}. {REFS[key]}"); r.font.size = Pt(10.5)
    return doc


def title_page(WORDS="body text, excluding abstract, figure legends and references"):
    d = docx.Document()
    st = d.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    for s in d.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(1)
    def H(t):
        p = d.add_paragraph(); r = p.add_run(t); r.bold = True
        p.paragraph_format.space_before = Pt(10); p.paragraph_format.space_after = Pt(2)
    p = d.add_paragraph(); r = p.add_run(TITLE); r.bold = True; r.font.size = Pt(15)
    p = d.add_paragraph(); r = p.add_run(SUBTITLE); r.italic = True
    H("Rubric"); d.add_paragraph("Hypotheses (Insights & Perspectives)")
    H("Author"); d.add_paragraph(f"{AUTHOR}\n{AFFIL}\nORCID: https://orcid.org/{ORCID}")
    H("Corresponding author"); d.add_paragraph(f"{AUTHOR}, {EMAIL}")
    H("Acknowledgements"); d.add_paragraph("None.")
    H("Conflict of interest"); d.add_paragraph("The author declares no conflict of interest. No potential "
                                               "conflicts, financial or personal, exist.")
    H("Funding"); d.add_paragraph("This research received no specific grant from any funding agency in the "
                                  "public, commercial, or not-for-profit sectors.")
    H("Word count"); d.add_paragraph(WORDS)
    d.core_properties.author = AUTHOR
    d.save(os.path.join(HERE, "Sandler_NeutralMasking_BioEssays_TitlePage.docx"))


if __name__ == "__main__":
    doc = build(docx.Document(), with_front=True)
    doc.core_properties.author = AUTHOR
    out = os.path.join(HERE, "Sandler_NeutralMasking_BioEssays.docx")
    doc.save(out)
    body = CITE.sub("", " ".join(t for k, t in S if k == "p"))
    title_page(f"{len(body.split())} words of body text (abstract, box, table, figure legends, "
               f"declarations and the {len(order)} references excluded). 2 figures, 2 tables, 1 box.")
    print("body words:", len(body.split()))
    print("abstract words:", len(ABSTRACT.split()))
    print("intro words:", len(CITE.sub("", " ".join(t for k, t in S[1:7] if k == "p")).split()))
    ci = next(i for i, (k, t) in enumerate(S) if k == "h1" and t == "Conclusions")
    conc = []
    for k, t in S[ci + 1:]:
        if k == "h1":
            break
        if k == "p":
            conc.append(t)
    print("conclusions words:", len(CITE.sub("", " ".join(conc)).split()))
    print("references:", len(order), "title words:", len(TITLE.split()), "subtitle:", len(SUBTITLE.split()))
    print("uncited refs:", sorted(set(REFS) - set(order)))
