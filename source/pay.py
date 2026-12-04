"""Preview content for the Pay fees page. On WordPress the fees come from WooCommerce products in the "fees" category
and the payment methods from the enabled gateways (see bignxt_pay_fees / bignxt_pay_methods in bignxt-home.php)."""
# Sample fees for the preview only. Real names, descriptions and prices are set in WooCommerce.
SAMPLE = [
 ('Application fee', 'Pay once when you apply. We start reviewing your application as soon as it arrives.', 'AED 500'),
 ('Programme deposit', 'Secures your seat after you accept an offer. It counts towards your tuition.', 'AED 2,500'),
 ('Certificate programme', 'Full fee for a three-module university certificate.', 'AED 4,950'),
 ('PMI exam preparation', 'Full fee for a PMP®, CAPM® or PMI-ACP® preparation course.', 'AED 1,850'),
]
METHODS = ('<dl><div><dt>Card</dt><dd>Pay the full amount by debit or credit card on our bank’s secure payment page.</dd></div>'
           '<div><dt>Tabby or Tamara</dt><dd>Split the amount into instalments, subject to their eligibility check and terms.</dd></div></dl>')
def sample(cv):
    li = ''.join(f'<li class="fee"><h3>{n}</h3><p>{d}</p><div class="amt"><b>{a}</b><small>or split with Tabby or Tamara</small></div>'
                 f'<a class="btn o" href="#fees">Pay now {cv}</a></li>' for n, d, a in SAMPLE)
    return f'<ul class="fees">{li}</ul><p class="sample">Sample fees for this preview. On the website, fees and prices come from WooCommerce.</p>'
