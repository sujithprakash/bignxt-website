"""PROPOSED corporate award portfolio. Titles and credit below certificate/diploma level are BIGNxt proposals
awaiting university approval; module names and master's degrees are the ones published on bignxt.com."""
import re
G, R, A = 'GEM Alpine Business School', 'Royal Roads University', 'American Imperial University'
# Stack rule (modelled on one master's split into non-overlapping blocks): a certificate is 3 modules; certificates 1 + 2 = PG Certificate;
# the remaining certificates and core modules = PG Diploma; the capstone or final modules = master's. No module is used twice in a pathway.
CREDIT = {G: ('15 ECTS', '30 ECTS', '60 ECTS', '90 ECTS'), A: ('9 US credits', '18 US credits', '36 US credits', '41 US credits'), R: ('9 credits', '18 credits', '27 credits', 'Full degree')}
# id: (further certificates, core modules added for the PG Diploma, final step to the master's)
MORE = {
 'ai': ([('Certificate in AI for Business Leaders', ['AI for Business Strategy & Productivity', 'Applied Artificial Intelligence', 'Responsible AI: Ethics, Legal & Societal Risks'])],
        ['Data Governance & Cybersecurity for AI Systems', 'Managerial Finance', 'Research Methods', 'Professional Practice'], ['Capstone Project in Artificial Intelligence & Data Science']),
 'fin': ([('Certificate in Financial Leadership', ['Finance for Global Strategic Managers', 'Leadership and Strategic Management in a Globalized World', 'International Negotiations'])],
        ['Research Methods', 'Professional Practice'], ['Capstone Project or Dissertation in FinTech & Digital Finance']),
 'gba': ([('Certificate in Global Strategy & Finance', ['Strategic Planning', 'Finance for Global Strategic Managers', 'Legal Environment in International Business'])],
        ['Research Methods', 'Professional Practice'], ['Capstone Project or Dissertation in Global Business Administration']),
 'exec': ([('Certificate in Responsible Operations', ['Operations Management', 'Ethics, Law & Governance', 'Sustainability'])],
        [], ['Organizational Behaviour', 'Marketing', 'Environment of Management', 'Foundation module']),
 'ib': ([('Certificate in People & Financial Management', ['Business Management and Leadership', 'Human Resource Management', 'Managerial Finance']),
         ('Certificate in Business Decision Making', ['Managerial Economics', 'Business Intelligence and Analytics', 'Global Marketing Strategies'])], [], ['Dissertation']),
 'da': ([('Certificate in Financial & Process Analytics', ['Financial Data Analytics', 'Business Process Optimisation', 'Modelling Simulation and Optimisation']),
         ('Certificate in Intelligent Systems', ['Programming Concepts and Practice', 'Fuzzy Logics and Fuzzy System', 'Natural Learning Process'])], [], ['Project Dissertation']),
}
# id, field, tab label, university, (cert 1, modules), (cert 2, modules), diploma, PG diploma, master's
P = [
 ('ai', 'Data & AI', 'AI & data science', G,
  ('Certificate in Data Analytics using Python', ['Python Programming', 'Statistics', 'Data Analysis and Visualization']),
  ('Certificate in Machine Learning & Predictive Analytics', ['Machine Learning and Deep Learning Techniques', 'Data Mining and Predictive Analytics', 'Big Data and Cloud-based AI Systems']),
  'Postgraduate Certificate in Data Science', 'Postgraduate Diploma in AI & Data Science', 'Master of Artificial Intelligence and Applied Data Science'),
 ('fin', 'Finance', 'FinTech', G,
  ('Certificate in Digital Banking & Blockchain', ['Digital Finance Technologies and Infrastructure', 'Digital Banking, Payments & Platform-based Finance', 'Blockchain and Cryptocurrencies in Financial Services']),
  ('Certificate in RegTech & Financial Analytics', ['Regulatory Technology and Compliance Innovation', 'Predictive Analytics and AI in Financial Decision Making', 'Legal Environment in International Business']),
  'Postgraduate Certificate in FinTech', 'Postgraduate Diploma in FinTech & Digital Finance', 'Master of FinTech and Digital Finance'),
 ('gba', 'Leadership', 'Global leadership', G,
  ('Certificate in Global Leadership', ['Leadership and Strategic Management in a Globalized World', 'Organizational Behavior and Global Management', 'Human Resource Management in Multinational Environments']),
  ('Certificate in International Business Development', ['International Negotiations', 'Marketing in Global Contexts', 'Global Corporate Communications and Stakeholder Engagement']),
  'Postgraduate Certificate in Global Management', 'Postgraduate Diploma in Global Business Administration', 'Master of Global Business Administration'),
 ('exec', 'Leadership', 'Executive management', R,
  ('Certificate in Strategic Leadership & Change', ['Strategy', 'Leadership', 'Change Management']),
  ('Certificate in Finance for Managers', ['Accounting', 'Corporate Finance', 'Managerial Economics']),
  'Postgraduate Certificate in Management', 'Postgraduate Diploma in Executive Management', 'MBA in Executive Management'),
 ('ib', 'Global business', 'International business', A,
  ('Certificate in International Business', ['International Business & Global Strategies', 'Global Business Operations', 'Managing across Culture']),
  ('Certificate in Innovation & Digital Business', ['E-Business Operations', 'Innovation and Sustainability', 'Entrepreneurship for Startups']),
  'Postgraduate Certificate in International Business', 'Postgraduate Diploma in International Business', 'MBA in International Business'),
 ('da', 'Data & AI', 'Data analytics', A,
  ('Certificate in Business Intelligence', ['Database and Analytics Programming', 'Probability and Statistics for Data Analytics', 'Business Intelligence and Analytics']),
  ('Certificate in Machine Learning & Text Analytics', ['Machine Learning', 'Data Mining & Text Analysis', 'Neural Networks and Deep Learning']),
  'Postgraduate Certificate in Applied Data Analytics', 'Postgraduate Diploma in Data Analytics', 'MS in Data Analytics'),
]
# title, field, description, planned length
CPD = [
 ('Generative AI at Work', 'Data & AI', 'Prompting, checking and using AI output safely', '6 hours'),
 ('Agentic AI for Managers', 'Data & AI', 'Where AI agents fit, and how to supervise them', '6 hours'),
 ('Data Storytelling & Dashboards', 'Data & AI', 'Turn analysis into decisions people act on', '12 hours'),
 ('Responsible AI & Data Protection', 'Data & AI', 'Ethics, risk and governance for everyday users', '6 hours'),
 ('Finance for Non-Finance Managers', 'Finance', 'Read the numbers and make the business case', '12 hours'),
 ('First-time Manager', 'Leadership', 'Delegation, feedback and difficult conversations', '12 hours'),
 ('Leading Through Change', 'Leadership', 'Plan, communicate and sustain a change', '6 hours'),
 ('Cross-cultural Negotiation', 'Global business', 'Prepare and negotiate across markets', '6 hours'),
]
PMI = [
 ('PMP® exam preparation', 'For experienced project managers', '35 hours'),
 ('CAPM® exam preparation', 'For new and aspiring project managers', '23 hours'),
 ('PMI-ACP® exam preparation', 'For agile practitioners and delivery leads', 'Set with you'),
 ('PMI-RMP® exam preparation', 'For project risk specialists', 'Set with you'),
 ('PMI-CPMAI® exam preparation', 'For teams managing AI projects', 'Set with you'),
]

# Companies whose staff have studied with BIGNxt, shown only with their permission: name, or (name, 'logo-file.webp').
# Empty = the section is left out of WordPress; the local preview shows marked empty slots.
EMPLOYERS = []
def _m(d): return f'<svg viewBox="0 0 32 32" aria-hidden="true">{d}</svg>'
# Invented brands, for layout only. Never shown in WordPress.
SAMPLE = [
 ('Norvane', _m('<path d="M4 28V4l24 24V4"/>')), ('Halden&amp;Co', _m('<circle cx="16" cy="16" r="12"/><path d="M16 4v24"/>')),
 ('Lumatek', _m('<path d="M16 3v26M3 16h26M7 7l18 18M25 7 7 25"/>')), ('Orbisquare', _m('<path d="M4 4h24v24H4zM10 22l12-12"/>')),
 ('Ferrowise', _m('<path d="M4 26 16 6l12 20zM11 26l5-9 5 9"/>')), ('Pelagio', _m('<path d="M3 12q6-8 13 0t13 0M3 22q6-8 13 0t13 0"/>')),
 ('Quantora', _m('<circle cx="14" cy="14" r="10"/><path d="m20 20 9 9"/>')), ('Brightmoor', _m('<path d="M3 24h26M8 24a8 8 0 0 1 16 0M16 5v6M5 10l4 4M27 10l-4 4"/>')),
 ('Vectanis', _m('<path d="m4 5 12 22L28 5M11 5l5 10 5-10"/>')), ('Solvane', _m('<path d="M26 8q-10-8-18 0t8 8 8 8-18 0"/>')),
 ('Kestrelon', _m('<path d="M7 3v26M26 3 8 17l18 12"/>')), ('Altiva', _m('<path d="m3 27 9-16 6 9 4-6 7 13z"/>')),
]
def employers():
    if EMPLOYERS:
        li = ''.join(f'<li><img src="{{{{A}}}}/img/{e[1]}" alt="{esc(e[0])}" loading="lazy"></li>' if isinstance(e, tuple) else f'<li>{esc(e)}</li>' for e in EMPLOYERS)
        note = ''
    else:
        li = ''.join(f'<li>{m}<span>{n}</span></li>' for n, m in SAMPLE)
        note = '<p>Sample logos</p>'
    s = f'<section class="emps"><div class="w"><h2>Where our learners work</h2><ul>{li}</ul>{note}</div></section>'
    return s if EMPLOYERS else '<!--draft-->' + s + '<!--/draft-->'

def esc(s): return s.replace('&', '&amp;')
LOGO = {G: ('gem', 400, 85), R: ('rru', 264, 220), A: ('aiu', 400, 148)}
def logo(u):
    n, w, h = LOGO[u]
    return f'<img class="l-{n}" src="{{{{A}}}}/img/{n}.webp" alt="{u}" width="{w}" height="{h}" loading="lazy">'
def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
def do(t, who, dark=False):
    v = esc(f'{t} ({who})')
    return (f'<div class="do"><a class="btn{" lt" if dark else ""}" href="{{{{S}}}}/application-form/?programme={slug(t)}" aria-label="Apply now: {esc(t)}">Apply now {{{{CV}}}}</a>'
      f'<button type="button" class="add" aria-pressed="false" data-item="{v}" aria-label="Add {esc(t)} to your team plan">Add for team</button></div>')
KIND = {'cert': 'Certificate', 'dip': 'PG certificate', 'pgd': 'PG diploma', 'ms': 'Master’s degree', 'cpd': 'CPD (UK)', 'pmi': 'PMI exam preparation'}
def row(kind, field, t, desc, who, credit):
    w = logo(who) if who in LOGO else f'<em>{{{{CV}}}} {who}</em>'
    c = 'Planned ' + credit if credit[0].isdigit() and kind not in ('pmi', 'ms') else credit
    return f'<li class="row" data-kind="{kind}" data-field="{esc(field)}" data-uni="{esc(who) if who in LOGO else ""}"><span class="u">{w}</span><div class="tx"><h3>{esc(t)}</h3><p>{esc(desc)}</p><span class="cr">{KIND[kind]}</span><span class="cr">{c}</span></div>{do(t, who)}</li>'

def build(cv):
    rows = []
    for n, (i, f, lab, u, c1, c2, pgc, pgd, ma) in enumerate(P):
        c, (more, core, last) = CREDIT[u], MORE[i]
        used = [m for x in [c1, c2] + more for m in x[1]] + core + last
        assert len(used) == len(set(used)), f'{i}: module used twice'
        for c_ in [c1, c2] + more: rows.append(row('cert', f, c_[0], ', '.join(c_[1]), u, c[0]))
        rows.append(row('dip', f, pgc, f'Combines {c1[0][15:]} with {c2[0][15:]}', u, c[1]))
        rows.append(row('pgd', f, pgd, 'Adds ' + ', '.join([x[0][15:] for x in more] + core), u, c[2]))
        rows.append(row('ms', f, ma, 'Completes with ' + ', '.join(last), u, c[3]))
    for t, f, d, h in CPD: rows.append(row('cpd', f, t, d, 'CPD (UK)', h))
    for t, d, h in PMI: rows.append(row('pmi', 'Projects', t, d, 'PMI exam preparation', h))
    from itertools import zip_longest
    order = []
    for k in KIND:
        per = [[r for r in rows if f'data-kind="{k}"' in r and f'data-uni="{u}"' in r] for u in (G, A, R, '')]
        order += [r for g in zip_longest(*per) for r in g if r]
    assert len(order) == len(rows)
    rows = order
    def opt(attr, pairs): return ''.join(f'<button type="button" data-{attr}="{esc(k)}" aria-pressed="{"true" if not k else "false"}"><span>{esc(l)}</span></button>' for k, l in pairs)
    kinds = opt('kind', [('', 'All levels'), ('cert', 'Certificates'), ('dip', 'PG certificates'), ('pgd', 'PG diplomas'), ('ms', 'Master’s degrees'), ('cpd', 'CPD (UK)'), ('pmi', 'PMI exam preparation')])
    fields = opt('field', [('', 'All fields')] + [(x, x) for x in ('Data & AI', 'Finance', 'Leadership', 'Global business', 'Projects')])
    unis = opt('uni', [('', 'All universities'), (G, 'GEM'), (A, 'AIU'), (R, 'Royal Roads')])
    return {k: v.replace('{{CV}}', cv) for k, v in {'{{XEMPLOYERS}}': employers(), '{{XROWS}}': ''.join(rows), '{{XKINDS}}': kinds, '{{XFIELDS}}': fields, '{{XUNIS}}': unis}.items()}
