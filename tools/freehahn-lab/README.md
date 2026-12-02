# Freehahn Lab

A single self-contained page (`index.html`) for exploring the objects of Master 12, Supplements 22–30. Open it in any browser; nothing is installed and nothing is sent anywhere.

| Tab | What it does |
|---|---|
| Explorer 3D/4D/8D | Tesseract, 16-cell, 24-cell, 600-cell (the 120 icosians), 120-cell, F4, E8 in standard / Wilson / icosian coordinates, the E8 norm-4 shell, the Leech minimal vectors, or a pasted point set. Coxeter-plane projection computed from simple roots, rotation in any coordinate plane, 4D perspective, exact inner products, colouring by class / ring / inner product / norm, PNG and CSV export. |
| Octonions | Wilson's multiplication (i_t i_{t+1} = i_{t+3}), associators, Moufang check, membership in L, Ls, Ls̄, 2L; Fano plane; experiments over all root products. |
| Leech & Λ′ | Wilson's Λ_O and the Λ′ of Supplement 29: membership by Wilson's conditions and by the basis, coefficients, ⟨v,y1⟩, ⟨v,y2⟩, the s-action; in-browser enumeration of all 196560 minimal vectors with slot shapes, denominators, overlap and probe inner products. |
| Numbers | Z/n multiplication circles and order census (5040, ×71, w = 1361); GS / GS* Sophie Germain race; Cunningham chain census (157 below 10⁶, 890 below 10⁷); Brocard scan with quadratic-residue certificates; continued fraction of √(n!) and the Pell solution. |
| Notebook | Save the current view and results as a finding; export everything as JSON, Markdown or CSV. In the hosted copy, findings are stored in the page's private database; opened from this file, they last for the visit. |

Every count the page shows is recomputed in the browser from integer arithmetic. The statements it raised are certified separately in [`scripts/lab_observations.py`](../../scripts/lab_observations.py) (Supplement 30). The two 24×24 Leech bases embedded in the page are the same ones the certificate proves correct.
