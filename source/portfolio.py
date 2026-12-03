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
def employers():
    if EMPLOYERS:
        li = ''.join(f'<li><img src="{{{{A}}}}/img/{e[1]}" alt="{esc(e[0])}" loading="lazy"></li>' if isinstance(e, tuple) else f'<li>{esc(e)}</li>' for e in EMPLOYERS)
        note = ''
    else:
        li = '<li class="slot">Company logo</li>' * 12
        note = '<p>Draft: add real employer names here before launch.</p>'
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
def row(kind, field, t, desc, who, credit):
    w = logo(who) if who in LOGO else f'<em>{{{{CV}}}} {who}</em>'
    c = 'Planned ' + credit if credit[0].isdigit() and kind != 'pmi' else credit
    return f'<li class="row" data-kind="{kind}" data-field="{esc(field)}"><span class="u">{w}</span><div><h3>{esc(t)}</h3><p>{esc(desc)}</p></div><span class="cr">{c}</span>{do(t, who)}</li>'

def build(cv):
    rows, tabs, panes = [], '', ''
    for n, (i, f, lab, u, c1, c2, pgc, pgd, ma) in enumerate(P):
        c, (more, core, last) = CREDIT[u], MORE[i]
        used = [m for x in [c1, c2] + more for m in x[1]] + core + last
        assert len(used) == len(set(used)), f'{i}: module used twice'
        for c_ in [c1, c2] + more: rows.append(row('cert', f, c_[0], ', '.join(c_[1]), u, c[0]))
        rows.append(row('dip', f, pgc, f'Combines {c1[0][15:]} with {c2[0][15:]}', u, c[1]))
        rows.append(row('pgd', f, pgd, 'Adds ' + ', '.join([x[0][15:] for x in more] + core), u, c[2]))
        tabs += f'<button type="button" role="tab" id="bn-t-{i}" aria-controls="bn-p-{i}" aria-selected="{"false" if n else "true"}" tabindex="{-1 if n else 0}"><span>{esc(lab)}</span></button>'
        def ul(mods): return '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in mods) + '</ul>' if mods else ''
        def box(t, cr, inner, cls=''):
            return f'<div class="aw {cls}"><div><h3>{esc(t)}</h3>{inner}</div><div class="ft"><span class="cr">{cr if cls == "ma" else "Planned " + cr}</span>{do(t, u, cls in ("pg", "ma"))}</div></div>'
        adds = ''.join(f'<h4>{esc(x[0])}</h4>{ul(x[1])}' for x in more) + (f'<h4>Core modules</h4>{ul(core)}' if core else '')
        panes += (f'<div class="pane" role="tabpanel" id="bn-p-{i}" aria-labelledby="bn-t-{i}"{" hidden" if n else ""}><div class="by">{logo(u)}<span>Proposed awarding university</span></div>'
          f'<ol class="flow"><li><b>Certificate</b><div class="pair">{box(c1[0], c[0], ul(c1[1]))}{box(c2[0], c[0], ul(c2[1]))}</div></li>'
          f'<li><b>Postgraduate certificate</b>{box(pgc, c[1], "<h4>Combines</h4>" + ul([c1[0], c2[0]]), "di")}</li>'
          f'<li><b>Postgraduate diploma</b>{box(pgd, c[2], "<h4>Postgraduate certificate, plus</h4>" + adds, "pg")}</li>'
          f'<li><b>Master’s degree</b>{box(ma, c[3], "<h4>Postgraduate diploma, plus</h4>" + ul(last), "ma")}</li></ol></div>')
    for t, f, d, h in CPD: rows.append(row('cpd', f, t, d, 'CPD (UK)', h))
    for t, d, h in PMI: rows.append(row('pmi', 'Projects', t, d, 'PMI exam preparation', h))
    n = lambda k: sum(f'data-kind="{k}"' in r for r in rows)
    kinds = ''.join(f'<button type="button" data-kind="{k}" aria-pressed="{"true" if k == "cert" else "false"}">{l}<sup>{n(k)}</sup></button>' for k, l in (('cert', 'Certificates'), ('dip', 'PG certificates'), ('pgd', 'PG diplomas'), ('cpd', 'CPD (UK)'), ('pmi', 'PMI')))
    fields = ''.join(f'<button type="button" data-field="{esc(x)}" aria-pressed="{"true" if not x else "false"}">{esc(x) or "All fields"}</button>' for x in ('', 'Data & AI', 'Finance', 'Leadership', 'Global business'))
    return {k: v.replace('{{CV}}', cv) for k, v in {'{{XEMPLOYERS}}': employers(), '{{XTABS}}': tabs, '{{XPANES}}': panes, '{{XROWS}}': ''.join(rows), '{{XKINDS}}': kinds, '{{XFIELDS}}': fields}.items()}
