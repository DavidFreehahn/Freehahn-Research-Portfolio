#!/usr/bin/env python3
"""Split a long Markdown document into chapters that GitHub can render in full.

GitHub draws at most about 1,500 formulas on one page and shows "Unable to render expression" for every formula
after that. This tool cuts a document at its headings (never inside a fenced block or an HTML <div>) into chapters of
at most BUDGET formulas, writes them as OUTDIR/chapter-NN.md with previous/next links, and writes OUTDIR/README.md as
the contents page. Relative links are re-pointed from the document's old folder to OUTDIR, and HTML cross-references
(href="#id") are re-pointed to the chapter that holds the id. The text itself is kept exactly: joining the chapters
without their navigation lines gives back the input, which the tool checks before writing.

Usage: split_doc.py INPUT.md OUTDIR --title "Part 2: Brocard, Pell and the lattices" --level 2 [--budget 800]
                    [--map OLD=NEW ...] [--up ../README.md --up-title "Research record"] [--intro TEXT] [--heading H1]
--map takes repository paths (relative to the repository root) of files that have moved, for relinking.
"""
import argparse
import os
import re
import sys
from urllib.parse import unquote

FENCE = re.compile(r'^\s*(`{3,}|~{3,})')


def count(s):
    return len(re.findall(r'\$`.+?`\$', s)) + len(re.findall(r'^[ \t]*```math', s, re.M))


def split_at(lines, level):
    units, cur, fence, depth = [], [], None, 0
    head = re.compile(r'^#{%d} ' % level)
    for ln in lines:
        if fence is None and depth == 0 and head.match(ln) and cur:
            units.append(cur); cur = []
        cur.append(ln)
        m = FENCE.match(ln)
        if fence is None and m:
            fence = m.group(1)
        elif fence is not None:
            if re.match(r'^\s*%s{%d,}\s*$' % (re.escape(fence[0]), len(fence)), ln):
                fence = None
        else:
            depth += len(re.findall(r'<div\b', ln)) - len(re.findall(r'</div>', ln))
    units.append(cur)
    return units


def paragraphs(lines, budget):
    """Cut a section with no smaller headings between paragraphs (outside fences and divs), at most budget each."""
    out, cur, n, fence, depth = [], [], 0, None, 0
    for ln in lines:
        cur.append(ln)
        m = FENCE.match(ln)
        if fence is None and m:
            fence = m.group(1)
        elif fence is not None:
            if re.match(r'^\s*%s{%d,}\s*$' % (re.escape(fence[0]), len(fence)), ln):
                fence = None
        else:
            depth += len(re.findall(r'<div\b', ln)) - len(re.findall(r'</div>', ln))
        n += count(ln)
        if not ln.strip() and fence is None and depth == 0 and n >= budget // 2:
            out.append(cur); cur, n = [], 0
    if cur:
        out.append(cur)
    return out


def units_for(lines, level, budget):
    out = []
    for u in split_at(lines, level):
        if count('\n'.join(u)) <= budget:
            out.append(u)
        elif level < 4:
            out += units_for(u, level + 1, budget)
        else:
            out += paragraphs(u, budget)
    return out


def relink(text, old_dir, new_dir, pathmap, root):
    def fix(target):
        if target.startswith(('http:', 'https:', 'mailto:', '#')):
            return target
        path, sep, frag = target.partition('#')
        if not path:
            return target
        absold = os.path.normpath(os.path.join(old_dir, unquote(path)))
        key = os.path.relpath(absold, root)
        absnew = os.path.join(root, pathmap[key]) if key in pathmap else absold
        rel = os.path.relpath(absnew, new_dir)
        if path.endswith('/') and not rel.endswith('/'):
            rel += '/'
        return rel + (sep + frag if sep else '')
    return re.sub(r'(\]\()([^)\s]+)(\))', lambda m: m.group(1) + fix(m.group(2)) + m.group(3), text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input'); ap.add_argument('outdir')
    ap.add_argument('--title', required=True); ap.add_argument('--level', type=int, default=2)
    ap.add_argument('--budget', type=int, default=800); ap.add_argument('--map', action='append', default=[])
    ap.add_argument('--up', default='../README.md'); ap.add_argument('--up-title', default='Research record')
    ap.add_argument('--intro', default='')
    ap.add_argument('--heading', default='')
    ap.add_argument('--root', default='.')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    pathmap = dict(m.split('=', 1) for m in a.map)
    src = open(a.input, encoding='utf-8').read()
    lines = src.split('\n')
    units = units_for(lines, a.level, a.budget)
    assert sum(len(u) for u in units) == len(lines)

    chapters, cur, n = [], [], 0
    for u in units:
        c = count('\n'.join(u))
        if cur and n + c > a.budget:
            chapters.append(cur); cur, n = [], 0
        cur.append(u); n += c
    chapters.append(cur)
    texts = ['\n'.join('\n'.join(u) for u in ch) for ch in chapters]
    if '\n'.join(texts) != src:
        sys.exit('self-check failed: the chapters do not join back into the input')

    N = len(texts)
    name = lambda i: 'chapter-%02d.md' % (i + 1)
    where = {}
    for i, t in enumerate(texts):
        for ident in re.findall(r'\bid="([^"]+)"', t):
            where[ident] = name(i)
    old_dir = os.path.dirname(os.path.abspath(a.input))
    new_dir = os.path.abspath(a.outdir)
    os.makedirs(new_dir, exist_ok=True)

    def nav(i):
        parts = [f'**[{a.up_title}]({a.up}) › [{a.title}](README.md) › Chapter {i + 1} of {N}**']
        if i > 0: parts.append(f'[← Chapter {i}]({name(i - 1)})')
        if i < N - 1: parts.append(f'[Chapter {i + 2} →]({name(i + 1)})')
        return ' · '.join(parts)

    def heads(ci, ch):
        out = []
        for ui, u in enumerate(ch):
            first = next((l for l in u if l.strip()), '')
            m = re.match(r'^(#{1,6}) (.*)', first)
            out.append(('Opening' if ci == 0 and ui == 0 else '(continued)') if not m or (ci == 0 and ui == 0 and m.group(1) == '#') else m.group(2).strip())
        return out

    contents = []
    for i, (ch, t) in enumerate(zip(chapters, texts)):
        body = relink(t, old_dir, new_dir, pathmap, root)
        body = re.sub(r'href="#([^"]+)"', lambda m: f'href="{where[m.group(1)]}#{m.group(1)}"'
                      if m.group(1) in where and where[m.group(1)] != name(i) else m.group(0), body)
        with open(os.path.join(new_dir, name(i)), 'w', encoding='utf-8') as f:
            f.write(nav(i) + '\n\n---\n\n' + body.strip('\n') + '\n\n---\n\n' + nav(i) + '\n')
        contents.append((i, heads(i, ch), count(t)))

    with open(os.path.join(new_dir, 'README.md'), 'w', encoding='utf-8') as f:
        f.write(f'# {a.heading or a.up_title + ", " + a.title}\n\n**[{a.up_title}]({a.up}) › {a.title}**\n\n')
        if a.intro:
            f.write(relink(a.intro, old_dir, new_dir, pathmap, root) + '\n\n')
        f.write(f'In {N} chapters, so that GitHub draws every formula (it stops after about 1,500 on one page).\n\n')
        for i, hs, c in contents:
            f.write(f'**[Chapter {i + 1}]({name(i)})**\n\n' + '\n'.join(f'- {h}' for h in hs) + '\n\n')
    print(f'{a.input}: {N} chapters, formulas per chapter: {[c for _, _, c in contents]}')


if __name__ == '__main__':
    main()
