---
numero: 6
fecha: 2026-12-07
doi: "10.5281/zenodo.25064155"
titulo: "Can a pocket NIR scanner detect subclinical mastitis in goat milk?"
idea: "A handheld NIR spectrometer, reading milk through the tube with no preparation, correctly classified 84% of samples when separating inflamed from healthy udder halves according to cathelicidin. Promising as a quick screening tool, but still exploratory."
etiquetas: ["mastitis", "NIR", "milk quality", "rapid diagnostics"]
borrador: false
articulo:
  titulo: "Portable near-infrared spectroscopy and linear support vector machine classifiers for rapid screening of subclinical inflammation in dairy goat milk"
  autores: "Tangorra F, Ighina E, Buoio E, Santandrea F, Penati M, Fusar Poli S, Mezzetti M, Addis MF"
  revista: "JDS Communications"
  anio: 2026
  doi: "10.3168/jdsc.2026-1021"
  accesoAbierto: true
---

## What did they ask?

In goats, subclinical mastitis, the kind you cannot see, is much more common than clinical mastitis. Detecting it is not easy: somatic cell count (SCC) is higher and more variable in goats than in cows, changes a lot over lactation, and the California Mastitis Test depends on who performs it.

Cathelicidin is an antimicrobial peptide released by the udder when it is inflamed, and it is considered a more specific marker than SCC in goats. But it has to be measured in the laboratory.

The authors, from the University of Milan, asked whether a portable near-infrared (NIR) spectrometer, combined with a machine-learning algorithm, could detect within seconds the milk changes associated with inflammation.

## What did they do?

They collected 228 half-udder milk samples from 114 Saanen and Alpine goats on two farms in northern Italy, in late lactation (about 239 days). Goats with clinical mastitis were excluded.

- **They scanned each sample with a handheld NIR device** (900–1,700 nm), directly through the plastic tube, without any preparation.
- **They used two reference criteria**: the presence or absence of cathelicidin in the milk, and an SCC above 1,000,000 cells/mL.
- **They trained a model** on 171 samples and tested it on the other 57, which the model had not seen.

## What did they find?

**With cathelicidin as the reference, NIR performed reasonably well.** In the 57 validation samples it was right 84% of the time: it recognised 69% of inflamed udder halves (sensitivity) and 90% of healthy ones (specificity).

**With SCC as the reference, it performed worse**: 65% correct, with 52% sensitivity and 72% specificity. Even so, the difference between the two models was not statistically significant, because the validation set was small.

**Inflammation was common and mostly due to minor staphylococci.** 35% of samples contained cathelicidin, and 17% were culture-positive, mainly for *Staphylococcus caprae* and *S. equorum*.

## Why does it matter?

A pocket device that gives a result in seconds, with no reagents or preparation, could serve as a **first screen on the farm**: flagging which udder halves should be tested in the laboratory or watched more closely.

The authors are clear about it: it does not replace bacteriological culture, it does not identify the pathogen and, with its current sensitivity, it would miss roughly one in three inflamed udder halves. It is a triage tool, not a diagnostic one.

## Limitations

- **A small, exploratory study**: two farms and only 57 samples for validation. It needs confirming with more farms and independent data.
- **Late lactation only.** At the end of lactation, udder involution can also raise cathelicidin, so results may not hold equally at other stages.
- **The two udder halves of a goat are not independent**, and the analysis did not account for this, as the authors acknowledge. One possible weakness they do not mention: because samples were split at random, the two halves of the same goat may have ended up one in training and one in validation, which could make the results somewhat optimistic.
- **The plastic tube also absorbs in the NIR range**, and its influence on the signal was not checked.
- **Neither reference is perfect.** Cathelicidin, recorded only as present or absent, and SCC are not definitive standards of inflammation.
