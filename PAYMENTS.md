# Online payments on bignxt.com: setup guide

The BIGNxt Home plugin (v2.0.0) adds a **Pay fees** page. Students choose a fee, add their application or student ID, and pay at the WooCommerce checkout by card (RAKBANK), Tabby or Tamara.

Do the steps in order on a **staging copy** of the site first, and take a full backup before touching the live site.

## 1. Accounts (outside WordPress)

| Provider | What to ask for | What you get back |
| --- | --- | --- |
| RAKBANK | E-commerce merchant account (RAKBANKpay) with a **hosted checkout** for WooCommerce. Ask which gateway they issue (Mastercard MPGS or Visa CyberSource) and for **test** credentials too. | Merchant ID, API username/password or keys, test and live URLs |
| Tabby | Merchant account at tabby.ai. Ask whether they accept education fees and the **maximum order value**. | Public and secret keys (test and live) |
| Tamara | Merchant account at tamara.co. Same questions. | API token, notification key (test and live) |

Have these ready: trade licence (activity must allow collecting these fees), bank account for settlement, Emirates ID of the signatory, website URL.

## 2. Pages the bank and providers will check

Make sure these exist and are linked in the footer (the plugin footer already links Privacy, Terms and Refunds):

- Refund and cancellation policy at `/refund-policy/` (the Pay fees FAQ links here)
- Terms and conditions, privacy policy
- Contact details with a UAE address and phone
- Prices shown in AED

## 3. WooCommerce

1. Plugins > Add New > install and activate **WooCommerce**. Skip its setup wizard's extra plugins.
2. WooCommerce > Settings > General: store address in the UAE, selling location UAE (or all countries you take students from), currency **UAE dirham (AED)**, currency position **Left with space**, 2 decimals. The plugin shows the symbol as "AED".
3. Settings > Accounts & Privacy: allow guest checkout.
4. Settings > Emails: check the "Processing order" and "Completed order" emails go out from a BIGNxt address. These are the receipts.
5. WooCommerce creates Cart, Checkout and My account pages. Leave them in place.

## 4. Fees

1. Products > Categories: add a category named **Fees** with the slug **fees**.
2. For each fee, Products > Add New:
   - Name (for example "Application fee") and **Short description** (one sentence, shown on the card)
   - Regular price in AED
   - Tick **Virtual** (no shipping)
   - Inventory tab: tick **Sold individually**
   - Category: **Fees**
   - Catalogue visibility: **Hidden**, so fees don't appear in shop listings
   - Order on the Pay fees page: Product data > Advanced > Menu order (lower comes first)
3. Tuition or custom amounts: WooCommerce > Orders > Add order, add the fee or a custom line, set the customer's email, then **Order actions > Send order details to customer**. The email has a "Pay for this order" link that opens the same checkout.

## 5. Payment plugins

Install each from its provider. Paste **test** keys first and switch test mode on.

- **RAKBANK**: the WooCommerce plugin for the gateway they issue (for MPGS, Mastercard's "Mastercard Gateway" plugin). Choose **hosted checkout / redirect**, so card numbers are typed on the bank's page and never on bignxt.com. The FAQ on the Pay fees page says this, so it must stay true.
- **Tabby**: "Tabby Checkout" from Plugins > Add New, then WooCommerce > Settings > Payments > Tabby.
- **Tamara**: "Tamara Checkout" from Plugins > Add New, then WooCommerce > Settings > Payments > Tamara.

Keep API keys only in these settings screens. Don't email them or paste them into pages.

The Pay fees page reads which gateways are enabled. "or split with Tabby or Tamara" appears on fee cards only when one of them is switched on, and "Ways to pay" lists only the methods in use.

## 6. The Pay fees page

1. Pages > Add New, title **Pay fees**, slug **pay-fees**.
2. Page Attributes > Template: **BIGNxt Pay Fees**. Publish.
3. LiteSpeed Cache: purge all after adding or changing fees or gateways. Make sure Cart, Checkout and My account are excluded from cache (LiteSpeed does this for WooCommerce by default; check under Cache > Excludes).

What the plugin adds at checkout:

- A "Pay now" button empties the cart and adds just that fee, so each payment is for one item.
- An optional **Application or student ID** field. It shows on the order in WooCommerce > Orders.
- Orange "Place order" button and BIGNxt blue for selected options.

## 7. Test before going live

With test keys on staging, for each method:

1. Pay a fee with the provider's test card or test customer.
2. Check the order shows **Processing** in WooCommerce > Orders, with the student ID.
3. Check the receipt email arrives.
4. Refund it from the order screen and check the refund reaches the provider.
5. Try a failed payment (the provider's decline test card) and check the order is not marked paid.

Then swap in live keys, switch test mode off, and make one small real payment and refund.

## 8. Optional: Zoho

To see payments in Zoho CRM, use Zoho Flow (WooCommerce "New order" trigger) or a WooCommerce webhook (Settings > Advanced > Webhooks, topic "Order updated") pointing at your Zoho endpoint.
