# Freehahn Framework — canonical documents

Current to **2 October 2026**. Two layers:

- **Baseline** — [FREEHAHN-FRAMEWORK.md](FREEHAHN-FRAMEWORK.md): the framework as it stands, with the definitions in force and no revision history. Start here, and return here when continuing any line of work.
- **Working record** — Master Supplement 12 and its companions: full proofs, every revision, the registry and the audits. The pre-Master-12 archive (`archive/framework-paper/`) stays in the working repository [DavidFreehahn/freehahn-portfolio](https://github.com/DavidFreehahn/freehahn-portfolio) and is superseded where these files say so.

| File | Contents |
|---|---|
| [FREEHAHN-FRAMEWORK.md](FREEHAHN-FRAMEWORK.md) | **Baseline.** Current definitions (GS, cells, the Brocard–Pell dictionary) and results, graded, with pointers into the master |
| [FREEHAHN-MASTER-11.md](FREEHAHN-MASTER-11.md) | Master Reference 11 (11 September 2026), every statement and proof, rendered from [freehahn_master-11.tex](freehahn_master-11.tex) |
| [FREEHAHN-PROGRAM.md](FREEHAHN-PROGRAM.md) | Research program and premise; Brocard–Ramanujan literature table; summary of what is proved; reproducibility; literature |
| [FREEHAHN-MASTER-12-front.md](FREEHAHN-MASTER-12-front.md) | Front matter only: relation to Master 11, grading standard, independent verification, contents |
| [FREEHAHN-MASTER-12.md](FREEHAHN-MASTER-12.md) | Full master: §§0–14, Appendix P (PARI/GP), Supplements 15–55, Registry 1–159 |
| [FREEHAHN-LEMMAS.md](FREEHAHN-LEMMAS.md) | Lemma record for the $n!$ machine, with the Supplement 24 record table |
| [FREEHAHN-GS-ROTATION.md](FREEHAHN-GS-ROTATION.md) | Supplement 25 companion: how the current GS was derived (the half-turn), with full checks |
| [FREEHAHN-PROOFS-2.1-4.1-2.5.md](FREEHAHN-PROOFS-2.1-4.1-2.5.md) | Proposition 2.0, Theorems 2.1 and 4.1, Lemma 5.1, Proposition 2.5, with the repaired statements |

## Where to start

1. **Baseline**, for the current statements.
2. **Program**, §§1–3, for the premise and the literature.
3. **Proofs**, for the Brocard–Pell dictionary in full.
4. **Master 12**, §8 (Status), then Supplements 22–24 for the Golay standard, $H\cong 2{\cdot}A_8$, Gross–Zagier, and the archive audit.

## Floor, 1 October 2026

Open in the program: Brocard–Ramanujan for $n\ge 8$ (Open 7.3), and the Logged rows of Registry §R. New pointer: the $[72,36,16]$ code problem at $p=71$ (24.A2), open in the literature and not claimed here.

## Not in this repository

- The explorer source (`src/lib/framework/…`) and `mers_golay.py`, `gz_verify.py`, which the documents cite. (`verify.gp` and its stdlib twin `verify_pari.py` were restored to `scripts/` from the `main` branch in October 2026; the twin runs in CI.)

The certified standard-library programs are in [`../scripts/`](../scripts/).

## Naming

From 1 October 2026, **GS** means the set of baseline Definition 3.1 (residues \(T_{210}\), digital roots \(\{1,2,5,8\}\) mod 630). Records dated before Supplement 25, and everything under `archive/` in the working repository, use "GS" for the earlier residue list \(S_{210}\), which is now the companion set GS\(_-\).

## Note on notation

The documents use `\( … \)` LaTeX delimiters. GitHub's Markdown preview does not render those; any MathJax/KaTeX viewer (VS Code, Obsidian, Typora, pandoc) does.
