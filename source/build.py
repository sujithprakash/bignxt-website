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
T = [
 ('mba', 'MBA', 'Lead the business you already know', 'Six MBAs, from general management to healthcare.', 't-mba', k[:6]),
 ('ai', 'AI &amp; data science', 'Work on the technology, not around it', 'Master’s degrees in AI, data and computing for people building the next systems.', 't-ai', k[6:10]),
 ('dba', 'Doctorate', 'Turn experience into original research', 'Doctoral study for senior professionals ready to contribute to their field.', 't-dba', k[10:12]),
 ('tech', 'Emerging tech', 'Move where the industry is heading', 'FinTech, analytics and computing degrees for a changing market.', 't-tech', [k[12], k[8], k[9]]),
 ('pgd', 'PG diploma', 'A shorter route to the next level', 'Management and leadership diplomas you can finish in nine months.', 't-pgd', k[13:]),
]
tabs = ''.join(f'<button type="button" role="tab" id="bn-t-{t[0]}" aria-controls="bn-p-{t[0]}" aria-selected="{"false" if n else "true"}"><span>{t[1]}</span></button>' for n, t in enumerate(T))
LOGO = {G: 'gem.webp', RR: 'rru.webp', EU: 'eu.webp', AI: 'aiu.webp', EB: 'euclea.svg'}
def logo(u): return f'<img src="{{{{A}}}}/img/{LOGO[u]}" alt="{u}" loading="lazy">'
def row(s):
    t, u, d, c = D[s]
    return f'<a class="prog" href="{P}{s}/"><span class="lg">{logo(u)}</span><b>{t}</b><span class="meta"><span>{d}</span>{"<span>" + c + "</span>" if c else ""}{CV}</span></a>'
panels = ''
for i, l, h, p, im, L in T:
    panels += f'<div class="panel" role="tabpanel" id="bn-p-{i}" aria-labelledby="bn-t-{i}"><div class="pb"><div class="ph"><img src="{{{{A}}}}/img/{im}.webp" alt="" loading="lazy"></div><h3>{h}</h3><p>{p}</p><a class="btn" href="{S}/application-form/">Apply now {CV}</a></div><div class="list">{"".join(map(row, L))}</div></div>\n'
mega = ''.join(f'<div><b>{l}</b>' + ''.join(f'<a href="{P}{s}/">{D[s][0]}<small>{D[s][1]}</small></a>' for s in L) + '</div>' for l, L in [('MBA', k[:6]), ('AI &amp; data science', k[6:10]), ('Doctorate and FinTech', k[10:13]), ('PG diploma', k[13:])])
unis = ''.join(f'<a class="uni" href="{U}{s}/"><i><img src="{{{{A}}}}/img/{im}" alt="{n}" loading="lazy"></i><span>View programmes {CV}</span></a>' for s, im, n in [
 ('royal-roads-university', 'rru.webp', RR), ('gem-alpine-business-school', 'gem.webp', G), ('american-imperial-university', 'aiu.webp', AI),
 ('euclea-business-school', 'euclea.svg', EB), ('european-global-institute-of-innovation-technology', 'eu.webp', EU)])
logos = ''.join(f'<li>{logo(u)}</li>' for u in (G, RR, AI, EB, EU))
body = (R / 'source/body.html').read_text('utf8')
i, j = body.index('<main>'), body.index('</main>') + 7
corp = body[:i].replace('href="{{C}}"', 'href="{{C}}" aria-current="page"') + (R / 'source/corporate.html').read_text('utf8') + body[j:]
from portfolio import build
for a, b in build(CV).items(): corp = corp.replace(a, b)
pay = body[:i].replace('href="#programmes" class="mob"', 'href="{{S}}/#programmes" class="mob"') + (R / 'source/pay.html').read_text('utf8') + body[j:]
import pay as paydata
for a, b in [('{{TABS}}', tabs), ('{{PANELS}}', panels), ('{{MEGA}}', mega), ('{{LOGOS}}', logos), ('{{UNIS}}', unis), ('{{CV}}', CV), ('{{S}}', S)]:
    body, corp, pay = (x.replace(a, b) for x in (body, corp, pay))
F = 'https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400..700&amp;family=Instrument+Serif:ital@1&amp;display=swap'
HEAD = '<meta name="viewport" content="width=device-width,initial-scale=1">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
for name, theme, src in (('design-1-standard', '', body), ('design-2-single-colour', 'mono', body), ('design-3-multi-colour', 'multi', body), ('corporate-training', '', corp), ('pay-fees', '', pay)):
    css = ''.join(f'<link rel="stylesheet" href="bignxt-home/assets/{c}.css">' for c in {'corporate-training': ['corporate'], 'pay-fees': ['corporate', 'pay']}.get(name, []))
    js = '<script src="bignxt-home/assets/corporate.js"></script>' if src is corp else ''
    src = src.replace('{{XFEES}}', paydata.sample(CV)).replace('{{XMETHODS}}', paydata.METHODS).replace('{{PAY}}', 'pay-fees.html')
    (R / f'{name}.html').write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8">\n{HEAD}<title>BIGNxt {name.replace("-", " ")}</title><link rel="stylesheet" href="{F}"><link rel="stylesheet" href="bignxt-home/assets/home.css">{css}</head><body>\n' + src.replace('{{A}}', 'bignxt-home/assets').replace('{{THEME}}', theme).replace('{{C}}', 'corporate-training.html').replace('{{FORM}}', '').replace('{{HOME}}', 'design-1-standard.html').replace(S + '/#programmes', 'design-1-standard.html#programmes') + f'\n<script src="bignxt-home/assets/home.js"></script>{js}</body></html>', 'utf8')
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
