# Source provenance

The graded values in `tests/expected.json` are transcribed from the following open-access article, and the richness figures are derived from the detection counts it reports. The canonical PDF is stored beside this note as `zhao2026_camera_trap_diversity.pdf` and copied verbatim into `environment/data/reference/` and `tests/reference/`.

Zhao W, Li M-M, Yan X-R, Zhang Z, Chen X-C, Chang Z-Q, Chen J-L, Ma J-J, Xu Z-P, Chen J-M, Lee PS, Zhang F (2026). Camera trap survey of mammal diversity and activity rhythms of threatened species in a subtropical forest of Huangshan Mountain, China. *Biodiversity Data Journal* 14: e184017. DOI 10.3897/BDJ.14.e184017. Licensed CC BY 4.0.

Graded transcriptions:

- Table 2, low altitude (400–780 m): 16 cameras, Shannon-Weiner 1.610, Pielou 0.594, Simpson 0.309.
- Table 2, mid-altitude (780–1,210 m): 16 cameras, Shannon-Weiner 1.687, Pielou 0.639, Simpson 0.259.
- Table 1, all fifteen species and their independent photos: 24, 49, 4, 6, 377, 515, 19, 1,420, 3,480, 318, 113, 5, 797, 1, 497, in the order printed on pages 8 and 9. The sum is 7,625, which matches the independent detections stated in the abstract and Results.
- Cover page: title, DOI, publication year 2026, journal *Biodiversity Data Journal*.

Derived richness figures, computed from the Table 1 counts and written to `tests/expected.json` by the reference solution:

- Observed richness is 15, matching the paper.
- Singletons, species with exactly one independent photo, number 1 (Pallas's Squirrel).
- Doubletons number 0.
- The bias-corrected abundance based Chao1 estimate is S + f1(f1 - 1) / (2(f2 + 1)) = 15 + 0 = 15.000. The uncorrected form, S + f1^2 / (2 f2), is undefined here because f2 is zero, so the corrected form is the only applicable one.
- Sampling completeness is observed richness divided by the estimate, 15 / 15 = 1.000, which reproduces the completeness of 1.0 the paper reports for its rarefaction curve.

Source PDF retrieved from the publisher at https://bdj.pensoft.net/article/184017/download/pdf/ . The article is also indexed at https://pmc.ncbi.nlm.nih.gov/articles/PMC12946825/ .
