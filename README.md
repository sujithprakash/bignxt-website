# BIGNxt home page redesign

Three colour designs of one home page. Open any file in a browser:

- `design-1-standard.html`: brand blue with red accents
- `design-2-single-colour.html`: blue only
- `design-3-multi-colour.html`: multi-colour

`bignxt-home/` is the WordPress plugin (`bignxt-home.zip` is the uploadable copy). It adds one page template per design.
It has not yet been tested inside WordPress; try it on staging or a draft page first.

To change content, edit `source/body.html` or `source/build.py`, then run `python source/build.py` and re-zip `bignxt-home/`.

## Stackable programmes page (individuals and employers)

`corporate-training.html` is the preview; `source/corporate.html` holds the copy and `source/portfolio.py` the proposed awards, CPD courses and PMI exam preparation.
In WordPress: create a page with slug `corporate-training` and choose the template "BIGNxt Stackable Programmes".
Proposal requests are emailed to contact@bignxt.com (filter `bignxt_proposal_to`). The site needs working outgoing mail;
if sending fails, the form opens the visitor's email app instead. The static preview always does that.

Employer logos: fill `EMPLOYERS` in `source/portfolio.py`. While it is empty the section is left out of the WordPress template.

## Pay fees page (WooCommerce, RAKBANK, Tabby, Tamara)

Preview: `pay-fees.html` (sample fees). In WordPress: create a page with slug `pay-fees` and choose the template "BIGNxt Pay Fees". Fees are WooCommerce products in the category `fees`. Full setup steps: [PAYMENTS.md](PAYMENTS.md).
