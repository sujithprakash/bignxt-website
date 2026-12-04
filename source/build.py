"""Builds the three design previews and bignxt-home/template-home.php from body.html. Edit programmes here."""
import pathlib, re
R = pathlib.Path(__file__).parent.parent
S = 'https://bignxt.com'; P = S + '/bignxt-programme/'; U = S + '/university/'
CV = '<svg class="cv" viewBox="0 0 259 234" aria-hidden="true"><use href="#bn-cv"/></svg>'
G, RR, EU, AI, EB = 'GEM Alpine Business School', 'Royal Roads University', 'European Global Institute of Innovation &amp; Technology', 'American Imperial University', 'Euclea Business School'
# slug: (title, university, length, credits), as published on bignxt.com
D = {
 'master-of-global-business-administration': ('Master of Global Business Administration', G, '12 months', '90 ECTS'),
 'mba-executive-management': ('MBA in Executive Management', RR, '1 year', ''),
 'master-of-business-administration-mba': ('Master of Business Administration (MBA)', EU, '12 months', '90 ECTS'),
 'mba-in-health-economics-healthcare-management': ('MBA in Health Economics &amp; Healthcare Management', EU, '12 months', '90 ECTS'),
 'mba-in-international-business': ('MBA in International Business', AI, '18 months', '41 US credits'),
 'master-of-business-administration': ('Master of Business Administration', EB, '12 months', '90 ECTS'),
 'master-of-artificial-intelligence-and-applied-data-science': ('Master of Artificial Intelligence and Applied Data Science', G, '12 months', '90 ECTS'),
 'ms-data-science-ai': ('MS Data Science &amp; AI', EU, '12 months', '90 ECTS'),
 'ms-in-data-analytics': ('MS in Data Analytics', AI, '18 months', '41 US credits'),
 'msc-in-computing': ('MSc in Computing', EB, '12 months', '90 ECTS'),
 'doctor-of-business-administration-dba': ('Doctor of Business Administration (DBA)', EU, 'Level 8', ''),
 'dba-in-strategic-leadership': ('DBA in Strategic Leadership', AI, '36 months', '65 US credits'),
 'master-of-fintech-and-digital-finance': ('Master of FinTech and Digital Finance', G, '12 months', '90 ECTS'),
 'postgraduate-diploma-in-management': ('Postgraduate Diploma in Management', EB, '9 months', '60 ECTS'),
 'postgraduate-diploma-in-strategic-leadership-responsible-management': ('Postgraduate Diploma in Strategic Leadership &amp; Responsible Management', EB, '9 months', '60 ECTS'),
}
k = list(D)
# id, tab label, card image, programmes (designer's order: MBA, Doctorate, AI & DS, Emerging Tech; PG Diploma instead of Bachelors, which BIGNxt does not list)
T = [
 ('mba', 'MBA', 'campus', k[:6]),
 ('dba', 'Doctorate', 't-dba', k[10:12]),
 ('ai', 'AI &amp; DS', 't-ai', k[6:10]),
 ('tech', 'Emerging Tech', 't-tech', [k[12], k[8], k[9]]),
 ('pgd', 'PG Diploma', 't-pgd', k[13:]),
]
tabs = ''.join(f'<button type="button" role="tab" id="bn-t-{t[0]}" aria-controls="bn-p-{t[0]}" aria-selected="{"false" if n else "true"}">{t[1]}</button>' for n, t in enumerate(T))
subj = ''.join(f'<option value="{t[0]}">{t[1]}</option>' for t in T)
LOGO = {G: 'gem.webp', RR: 'rru.webp', EU: 'eu.webp', AI: 'aiu.webp', EB: 'euclea.svg'}
def logo(u): return f'<img src="{{{{A}}}}/img/{LOGO[u]}" alt="{u}" loading="lazy">'
ICO = {'g': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
       't': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', 'l': '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M2 19h20"/>',
       'c': '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5"/>'}
def ico(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICO[n]}</svg>'
def months(d):
    import re as _re
    m = _re.match(r'(\d+) (month|year)', d)
    return '' if not m else str(int(m.group(1)) * (12 if m.group(2) == 'year' else 1))
area = {s: t[0] for t in reversed(T) for s in t[3]}
def row(s):
    t, u, d, c = D[s]
    meta = f'<span>{ico("t")}{d}</span><span>{ico("l")}Online</span>' + (f'<span>{ico("c")}{c}</span>' if c else '')
    text = re.sub('&amp;', '&', f'{t} {u} {d} {c}').lower()
    return f'<a class="pr" href="{P}{s}/" data-m="{months(d)}" data-area="{area[s]}" data-x="{text}"><i class="ic">{ico("g")}</i><span class="tx"><small>{u}</small><b>{t}</b><span class="mt">{meta}</span></span><span class="vp">View Programme</span></a>'
CHEV = '<svg class="pc-cv" viewBox="0 0 160 234" aria-hidden="true"><use href="#bn-co" fill="none" stroke="currentColor" stroke-width="3"/></svg>'
panels = ''
for i, l, im, L in T:
    panels += (f'<div class="fpanel" role="tabpanel" id="bn-p-{i}" aria-labelledby="bn-t-{i}"><div class="pcard"><div class="pc-im"><img src="{{{{A}}}}/img/{im}.webp" alt="" loading="lazy">{CHEV}</div>'
               f'<div class="pc-b"><small>Your next chapter begins now</small><b>{l}</b><a class="btn o sm" href="{P}{L[0]}/">Learn more <span aria-hidden="true">&rarr;</span></a></div></div>'
               f'<div class="rows">{"".join(map(row, L))}</div></div>\n')
allrows = ''.join(row(s) for s in k)
mega = ''.join(f'<div><b>{l}</b>' + ''.join(f'<a href="{P}{s}/">{D[s][0]}<small>{D[s][1]}</small></a>' for s in L) + '</div>' for l, L in [('MBA', k[:6]), ('AI &amp; data science', k[6:10]), ('Doctorate and FinTech', k[10:13]), ('PG diploma', k[13:])])
US = [('royal-roads-university', RR), ('gem-alpine-business-school', G), ('american-imperial-university', AI), ('euclea-business-school', EB), ('european-global-institute-of-innovation-technology', EU)]
unis = ''.join(f'<a class="ucard" href="{U}{s}/">{logo(n)}</a>' for s, n in US)
unilist = ''.join(f'<a href="{U}{s}/">{n}</a>' for s, n in US)
logos = ''.join(f'<li>{logo(u)}</li>' for u in (RR, G, AI, EU))
MAP = (R / 'source/worldmap.svg').read_text('utf8')
body = (R / 'source/body.html').read_text('utf8')
i, j = body.index('<main>'), body.index('</main>') + 7
corp = body[:i].replace('href="{{C}}"', 'href="{{C}}" aria-current="page"') + (R / 'source/corporate.html').read_text('utf8') + body[j:]
from portfolio import build
for a, b in build(CV).items(): corp = corp.replace(a, b)
pay = body[:i].replace('href="#programmes" class="mob"', 'href="{{S}}/#programmes" class="mob"') + (R / 'source/pay.html').read_text('utf8') + body[j:]
import pay as paydata
for a, b in [('{{TABS}}', tabs), ('{{PANELS}}', panels), ('{{ALLROWS}}', allrows), ('{{SUBJ}}', subj), ('{{MEGA}}', mega), ('{{LOGOS}}', logos), ('{{UNIS}}', unis), ('{{UNILIST}}', unilist), ('{{MAP}}', MAP), ('{{CV}}', CV), ('{{S}}', S)]:
    body, corp, pay = (x.replace(a, b) for x in (body, corp, pay))
F = 'https://fonts.googleapis.com/css2?family=Manrope:wght@400..800&amp;display=swap'
HEAD = '<meta name="viewport" content="width=device-width,initial-scale=1">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
for name, theme, src in (('design-1-standard', '', body), ('design-2-single-colour', 'mono', body), ('design-3-multi-colour', 'multi', body), ('corporate-training', '', corp), ('pay-fees', '', pay)):
    css = ''.join(f'<link rel="stylesheet" href="bignxt-home/assets/{c}.css">' for c in {'corporate-training': ['corporate'], 'pay-fees': ['corporate', 'pay']}.get(name, []))
    js = '<script src="bignxt-home/assets/corporate.js"></script>' if src is corp else ''
    src = src.replace('{{XFEES}}', paydata.sample(CV)).replace('{{XMETHODS}}', paydata.METHODS).replace('{{PAY}}', 'pay-fees.html')
    (R / f'{name}.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8">\n{HEAD}<title>BIGNxt {name.replace("-", " ")}</title><link rel="stylesheet" href="{F}"><link rel="stylesheet" href="bignxt-home/assets/home.css"><link rel="stylesheet" href="bignxt-home/assets/nxt.css">{css}</head><body>\n' + src.replace('{{A}}', 'bignxt-home/assets').replace('{{THEME}}', theme).replace('{{C}}', 'corporate-training.html').replace('{{FORM}}', '').replace('{{HOME}}', 'design-1-standard.html').replace(S + '/#programmes', 'design-1-standard.html#programmes') + f'\n<script src="bignxt-home/assets/home.js"></script>{js}</body></html>', 'utf8')
for name, src in (('home', body), ('corporate', corp), ('pay', pay)):
  src = src.replace('{{XFEES}}', '<?php bignxt_pay_fees(); ?>').replace('{{XMETHODS}}', '<?php bignxt_pay_methods(); ?>').replace('{{PAY}}', S + '/pay-fees/')
  (R / f'bignxt-home/template-{name}.php').write_text("""<?php
/* Generated by source/build.py. wp_head/wp_footer stay so Yoast, Site Kit and GTM keep working. */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
$bn = BIGNXT_HOME_URL . 'assets';
?><!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
""" + HEAD + """<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
""" + re.sub(r'(?s)<!--draft-->.*?<!--/draft-->', '', src).replace('{{C}}', S + '/corporate-training/').replace('{{HOME}}', S + '/').replace('{{FORM}}', "<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>").replace('{{A}}', '<?php echo esc_url( $bn ); ?>').replace('{{THEME}}', '<?php echo esc_attr( bignxt_home_theme() ); ?>') + """
<?php wp_footer(); ?>
</body>
</html>
""", 'utf8')
