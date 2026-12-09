#!/usr/bin/env python3
"""Rewrite the mathematics of Markdown files into the forms GitHub renders without altering.

GitHub applies Markdown's backslash escapes inside $...$ before MathJax sees it, so \\{ \\} lose their braces,
\\, prints a comma and \\# is an error; and it does not treat \\( \\) or \\[ \\] as math at all. This tool rewrites

    \\( x \\)   and   $x$      ->  $`x`$          (inline math: GitHub hands it to MathJax untouched)
    \\[ ... \\] and   $$...$$  ->  a ```math block, when the formula stands on lines of its own
    $$x$$ inside a paragraph   ->  $`\\displaystyle x`$

and replaces the commands GitHub's MathJax refuses or lacks: \\operatorname{X} -> \\mathop{\\mathrm{X}}\\nolimits,
{\\rm X} -> {\\mathrm{X}}, \\hbox{X} -> \\text{X}, psmallmatrix -> smallmatrix in parentheses. In table rows, | inside math becomes \\vert (and \\| becomes \\Vert),
because a table would split the cell there. Code spans, fenced code blocks and escaped dollars (\\$) are left alone.

Self-check: every character outside the math is kept exactly; the tool refuses to write a file otherwise.

Usage: python3 tools/github-math/github_math.py FILE.md [FILE.md ...]   (rewrites in place; running it twice changes nothing)
"""
import re
import sys

FENCE = re.compile(r'^(\s*)(`{3,}|~{3,})')
PH = '\x00%d\x00'


def fix_tex(tex, in_table=False):
    tex = re.sub(r'\\operatorname\s*\{([^{}]*)\}', r'\\mathop{\\mathrm{\1}}\\nolimits ', tex)
    for env in ('p', 'b', 'B', 'v', 'V'):          # mathtools' small matrices -> amsmath's smallmatrix in delimiters
        l, r = {'p': ('(', ')'), 'b': ('[', ']'), 'B': ('\\lbrace', '\\rbrace'), 'v': ('|', '|'), 'V': ('\\Vert', '\\Vert')}[env]
        tex = tex.replace('\\begin{%ssmallmatrix}' % env, '\\left%s\\begin{smallmatrix}' % l).replace('\\end{%ssmallmatrix}' % env, '\\end{smallmatrix}\\right%s' % r)
    tex = re.sub(r'\{\\rm\s+([^{}]*)\}', r'{\\mathrm{\1}}', tex)
    tex = re.sub(r'\\hbox\s*\{', r'\\text{', tex)
    if in_table:
        tex = tex.replace('\\|', '\\Vert ').replace('|', '\\vert ')
    return tex


def segments(lines):
    """Yield (is_fenced, [lines]) runs."""
    run, fence = [], None
    for ln in lines:
        m = FENCE.match(ln)
        if fence is None and m:
            if run: yield False, run
            run, fence = [ln], m.group(2)
        elif fence is not None:
            run.append(ln)
            if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= len(fence) and ln.strip() == m.group(2):
                yield True, run
                run, fence = [], None
        else:
            run.append(ln)
    if run: yield fence is not None, run


def display_pass(lines, spans):
    out, i = [], 0
    while i < len(lines):
        ln, s = lines[i], lines[i].strip()
        opener = '\\[' if s.startswith('\\[') else '$$' if s.startswith('$$') else None
        if not opener:
            out.append(ln); i += 1; continue
        closer = '\\]' if opener == '\\[' else '$$'
        rest = s[len(opener):]
        if rest.endswith(closer) and closer not in rest[:-len(closer)] and rest[:-len(closer)].strip():
            content, j = [rest[:-len(closer)]], i                      # whole formula on one line
        elif closer in rest:
            out.append(ln); i += 1; continue                           # text follows on the line: inline pass
        else:
            content, j = ([rest] if rest.strip() else []), i + 1
            while j < len(lines) and closer not in lines[j]:
                content.append(lines[j]); j += 1
            if j == len(lines) or not lines[j].rstrip().endswith(closer) or lines[j].count(closer) != 1:
                out.append(ln); i += 1; continue
            last = lines[j].rstrip()[:-len(closer)]
            if last.strip(): content.append(last)
        ind = ln[:len(ln) - len(ln.lstrip())]
        tex = [fix_tex(c.strip()) for c in content if c.strip()]
        new = '\n'.join([ind + '```math'] + [ind + t for t in tex] + [ind + '```'])
        spans.append(('\n'.join(lines[i:j + 1]), new))
        out.append(PH % (len(spans) - 1))
        i = j + 1
    return out


def inline_pass(text, spans):
    res, k, n = [], 0, len(text)
    while k < n:
        c = text[k]
        if c == '\x00':
            e = text.index('\x00', k + 1); res.append(text[k:e + 1]); k = e + 1; continue
        if text.startswith('$`', k) and text.find('`$', k + 2) != -1:   # already GitHub inline math
            e = text.find('`$', k + 2) + 2; res.append(text[k:e]); k = e; continue
        if c == '`':
            run = re.match(r'`+', text[k:]).group(0)
            e = k + len(run)
            while True:
                e = text.find(run, e)
                if e == -1 or text[e + len(run):e + len(run) + 1] != '`':
                    break
                e = re.match(r'`+', text[e:]).end() + e
            if e == -1:
                res.append(run); k += len(run)
            else:
                res.append(text[k:e + len(run)]); k = e + len(run)
            continue
        if c == '\\' and text[k + 1:k + 2] in ('$', '\\'):
            res.append(text[k:k + 2]); k += 2; continue
        disp = False
        if c == '\\' and text[k + 1:k + 2] == '(':
            e = text.find('\\)', k + 2)
            if e == -1:
                res.append(c); k += 1; continue
            orig, tex, k = text[k:e + 2], text[k + 2:e], e + 2
        elif text.startswith('$$', k):
            e = text.find('$$', k + 2)
            if e == -1:
                res.append('$$'); k += 2; continue
            orig, tex, disp, k = text[k:e + 2], text[k + 2:e], True, e + 2
        elif c == '$':
            e = k + 1
            while True:
                e = text.find('$', e)
                if e == -1 or text[e - 1] != '\\':
                    break
                e += 1
            if e == -1 or e == k + 1 or text[k + 1].isspace() or text[e - 1].isspace():
                res.append(c); k += 1; continue
            orig, tex, k = text[k:e + 1], text[k + 1:e], e + 1
        else:
            res.append(c); k += 1; continue
        if '`' in tex:
            raise ValueError('backtick inside math: ' + orig[:60])
        ls = text.rfind('\n', 0, k - len(orig)) + 1
        in_table = text[ls:].lstrip().startswith('|')
        tex = fix_tex(' '.join(t.strip() for t in tex.split('\n')).strip(), in_table)
        spans.append((orig, '$`' + ('\\displaystyle ' if disp else '') + tex + '`$'))
        res.append(PH % (len(spans) - 1))
    return ''.join(res)


def convert(src):
    if '\x00' in src:
        raise ValueError('file contains a NUL character')
    spans, parts = [], []
    for fenced, run in segments(src.split('\n')):
        if fenced:
            parts.append('\n'.join(run))
        else:
            parts.append(inline_pass('\n'.join(display_pass(run, spans)), spans))
    skeleton = '\n'.join(parts)

    def fill(which):
        t = skeleton
        while '\x00' in t:
            t = re.sub('\x00(\\d+)\x00', lambda m: spans[int(m.group(1))][which], t)
        return t
    if fill(0) != src:
        raise AssertionError('self-check failed: the text outside the math would change')
    return fill(1), spans


if __name__ == '__main__':
    for path in sys.argv[1:]:
        src = open(path, encoding='utf-8').read()
        new, spans = convert(src)
        inline = sum(r.startswith('$`') for _, r in spans)
        if new != src:
            open(path, 'w', encoding='utf-8').write(new)
        print(f'{path}: {inline} inline, {len(spans) - inline} display, '
              f'{"rewritten" if new != src else "already in GitHub form"}')
