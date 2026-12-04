#!/usr/bin/env python3
"""Generate chip and icon SVGs. Use with <img align="top">: chips are 22px with the 20px pill at the bottom, icons 16x20 with the glyph at the bottom, which centers them on a 24px text line. Chips: pills, tinted fill, colored text (Polars palette)."""
import os
W = {c: 6.6 for c in 'abcdefghijklmnopqrstuvwxyz0123456789'}
W.update({'m': 9.6, 'w': 9.0, 'i': 3.0, 'l': 3.0, 'j': 3.0, 'r': 4.4, 't': 4.2, 'f': 4.0, ' ': 3.4, '-': 4.0, '/': 4.0, '·': 3.4, 'k': 6.0, 's': 5.8, 'c': 6.0})
def tw(t): return sum(W.get(ch.lower(), 7.4 if ch.isupper() else 6.6) for ch in t)
PAL = {
 'danger': ('#FCEBEB', '#B42323', '#E04545'), 'warning': ('#FDF4E5', '#8A5A0B', '#E89C2A'),
 'success': ('#E8F8F0', '#126B47', '#1FA971'), 'info': ('#EFF5FF', '#0A4ACC', '#1E6BFF'),
 'neutral': ('#EEF1F6', '#2F3545', '#6B7589'), 'solid': ('#1E6BFF', '#FFFFFF', '#1E6BFF'),
 'outline': ('#FFFFFF', '#2F3545', '#9BA4B5'),
}
DOT = '<circle cx="{x}" cy="10" r="3.5" fill="{c}"/>'
def chip(name, text, pal, dot=True, dashed=False):
    bg, fg, accent = PAL[pal]
    pad = 8; dx = 12 if dot else 0
    w = round(pad + dx + tw(text) + pad)
    stroke = f' stroke="{accent}" stroke-width="1"' + (' stroke-dasharray="3 2"' if dashed else '') if pal == 'outline' or dashed else ''
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 -2 {w} 22" role="img" aria-label="{text}">'
           f'<title>{text}</title><rect x="0.5" y="0.5" width="{w-1}" height="19" rx="9.5" fill="{bg}"{stroke}/>'
           + (DOT.format(x=pad + 3.5, c=accent) if dot else '') +
           f'<text x="{pad+dx}" y="14" fill="{fg}" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="11.5" font-weight="600">{text}</text></svg>')
    open(f'chip/{name}.svg', 'w').write(svg)
# impact
chip('high', 'high', 'danger'); chip('medium', 'medium', 'warning'); chip('low', 'low', 'neutral')
chip('probe', 'probe', 'info'); chip('reproduce', 'reproduce', 'info'); chip('limit', 'limit', 'outline')
chip('question', 'question', 'warning', dashed=True)
# state
chip('open', 'open', 'outline'); chip('fixed', 'fixed', 'success'); chip('in-review', 'in review', 'info')
chip('proposed-accept', 'proposed: accept', 'warning', dashed=True); chip('proposed-fix', 'proposed: fix', 'info', dashed=True)
chip('accepted', 'accepted', 'neutral'); chip('deferred', 'deferred', 'neutral'); chip('pre-existing', 'pre-existing', 'outline')
chip('needs-decision', 'needs your decision', 'warning')
chip('review', 'review', 'info', dot=False); chip('fix', 'fix round', 'success', dot=False)
# icons, 20x20
BRAND = {'claude', 'codex'}  # from simple-icons 13.21.0 (CC0 data; marks are their owners'); kept as committed files
ICONS = {
 # unused placeholder for claude (generic asterisk)
 'claude': '<g transform="translate(10 10)" stroke="#D97757" stroke-width="2.6" stroke-linecap="round">' + ''.join(
     f'<line x1="0" y1="0" x2="0" y2="-7.5" transform="rotate({a})"/>' for a in range(0, 360, 45)) + '</g>',
 # Codex: terminal prompt glyph on dark tile
 'codex': '<rect x="1" y="1" width="18" height="18" rx="4.5" fill="#0E111B"/><path d="M5.5 7 L9 10 L5.5 13" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><line x1="10.5" y1="13.2" x2="14.5" y2="13.2" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
 'person': '<circle cx="10" cy="7" r="3.5" fill="#6B7589"/><path d="M3.5 17.5 C4 13 7 11.5 10 11.5 C13 11.5 16 13 16.5 17.5 Z" fill="#6B7589"/>',
 'check': '<circle cx="10" cy="10" r="8.5" fill="#1FA971"/><path d="M6 10.3 L8.8 13 L14 7.5" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'search': '<circle cx="10" cy="10" r="8.5" fill="#1E6BFF"/><circle cx="9.2" cy="9.2" r="3.3" fill="none" stroke="#fff" stroke-width="1.8"/><line x1="11.6" y1="11.6" x2="14" y2="14" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>',
 'pr': '<g fill="none" stroke="#6B7589" stroke-width="1.6"><circle cx="6" cy="4.5" r="2"/><circle cx="6" cy="15.5" r="2"/><circle cx="14" cy="15.5" r="2"/><line x1="6" y1="6.5" x2="6" y2="13.5"/><path d="M14 13.5 V8.5 C14 6.5 12.5 5 10.5 5 H9"/></g>',
}
for n, body in ICONS.items():
    if n in BRAND: continue
    open(f'icon/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="20" viewBox="0 -5 20 25" role="img" aria-label="{n}"><title>{n}</title>{body}</svg>')
# Animated "running" chip (SMIL animates inside <img>); a static fallback for reduced motion is "in-review".
def running(name, text):
    w = round(8 + 14 + tw(text) + 8)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="22" viewBox="0 -2 {w} 22" role="img" aria-label="{text}">'
           f'<title>{text}</title><rect x="0.5" y="0.5" width="{w-1}" height="19" rx="9.5" fill="#EFF5FF" stroke="#1E6BFF" stroke-width="1"/>'
           '<g transform="translate(13.5 10)"><circle r="4.5" fill="none" stroke="#B6D0FF" stroke-width="1.8"/>'
           '<path d="M0 -4.5 A4.5 4.5 0 0 1 4.5 0" fill="none" stroke="#1E6BFF" stroke-width="1.8" stroke-linecap="round">'
           '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="1s" repeatCount="indefinite"/></path></g>'
           f'<text x="22" y="14" fill="#0A4ACC" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif" font-size="11.5" font-weight="600">{text}</text></svg>')
    open(f'chip/{name}.svg', 'w').write(svg)
running('running', 'running'); running('reviewing', 'reviewing'); running('fixing', 'fixing')
chip('idle', 'idle', 'neutral'); chip('done', 'done', 'success')
# Short "proposed" chips for narrow table columns
chip('ask-accept', 'accept?', 'warning', dashed=True); chip('ask-fix', 'fix?', 'info', dashed=True)
