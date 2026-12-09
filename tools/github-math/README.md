# github-math

Rewrites the mathematics of Markdown files into the forms GitHub renders without altering them:

| Written as | Becomes |
|---|---|
| `\( x \)` or `$x$` | $`x`$ (GitHub passes it to MathJax untouched) |
| `\[ … \]` or `$$ … $$` on lines of their own | a `math` block |
| `$$x$$` inside a paragraph | $`\displaystyle x`$ |

It also replaces the commands GitHub's MathJax refuses or lacks (`\operatorname`, `{\rm …}`, `\hbox`, `psmallmatrix`), and writes `|` inside math as `\vert` in table rows. Code spans, fenced code and escaped dollars are left alone. It checks itself: every character outside the math is kept exactly, or the file is not written. Running it twice changes nothing.

```
python3 tools/github-math/github_math.py docs/*.md
```

Use it on any new supplement before it goes into `docs/`. CI ([`scripts/claims_index.py`](../../scripts/claims_index.py), check 6) fails if a formula GitHub cannot render gets in.
