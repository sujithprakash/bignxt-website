<?php
/**
 * Plugin Name: BIGNxt Home
 * Description: Adds BIGNxt Home page templates (standard, single colour, multi colour), a Stackable Programmes template and a Pay Fees template for WooCommerce. Choose one on any page under Page Attributes > Template. Deactivate to roll back.
 * Version: 2.0.0
 * Requires PHP: 7.4
 * License: GPL-2.0-or-later
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'BIGNXT_HOME_VER', '2.0.0' );
define( 'BIGNXT_HOME_URL', plugin_dir_url( __FILE__ ) );

/** Template slug => array( label, theme class ). */
function bignxt_home_designs() {
	return array(
		'bignxt-home-2026'        => array( 'BIGNxt Home: Standard', '' ),
		'bignxt-home-2026-single' => array( 'BIGNxt Home: Single colour', 'mono' ),
		'bignxt-home-2026-multi'  => array( 'BIGNxt Home: Multi colour', 'multi' ),
		'bignxt-corporate-2026'   => array( 'BIGNxt Stackable Programmes', '' ),
		'bignxt-pay-2026'         => array( 'BIGNxt Pay Fees', '' ),
	);
}

function bignxt_home_slug() {
	return is_page() ? (string) get_page_template_slug( get_queried_object_id() ) : '';
}

function bignxt_home_active() {
	return array_key_exists( bignxt_home_slug(), bignxt_home_designs() );
}

function bignxt_home_theme() {
	$designs = bignxt_home_designs();
	$slug    = bignxt_home_slug();
	return isset( $designs[ $slug ] ) ? $designs[ $slug ][1] : '';
}

add_filter(
	'theme_page_templates',
	function ( $templates ) {
		foreach ( bignxt_home_designs() as $slug => $design ) {
			$templates[ $slug ] = $design[0];
		}
		return $templates;
	}
);

add_filter(
	'template_include',
	function ( $template ) {
		if ( ! bignxt_home_active() ) {
			return $template;
		}
		$files = array(
			'bignxt-corporate-2026' => '/template-corporate.php',
			'bignxt-pay-2026'       => '/template-pay.php',
		);
		$slug  = bignxt_home_slug();
		return __DIR__ . ( isset( $files[ $slug ] ) ? $files[ $slug ] : '/template-home.php' );
	},
	9999
);

add_action(
	'wp_enqueue_scripts',
	function () {
		if ( ! bignxt_home_active() ) {
			return;
		}
		// This template draws its own header and footer, so Bricks' page CSS/JS is not needed here.
		foreach ( array( wp_styles(), wp_scripts() ) as $deps ) {
			foreach ( (array) $deps->queue as $handle ) {
				if ( 0 === strpos( $handle, 'bricks' ) ) {
					$deps->dequeue( $handle );
				}
			}
		}
		wp_enqueue_style( 'bignxt-home-fonts', 'https://fonts.googleapis.com/css2?family=Manrope:wght@400..800&display=swap', array(), null );
		wp_enqueue_style( 'bignxt-home', BIGNXT_HOME_URL . 'assets/home.css', array(), BIGNXT_HOME_VER );
		wp_enqueue_style( 'bignxt-nxt', BIGNXT_HOME_URL . 'assets/nxt.css', array( 'bignxt-home' ), BIGNXT_HOME_VER );
		wp_enqueue_script( 'bignxt-home', BIGNXT_HOME_URL . 'assets/home.js', array(), BIGNXT_HOME_VER, true );
		if ( 'bignxt-corporate-2026' === bignxt_home_slug() ) {
			wp_enqueue_style( 'bignxt-stack', BIGNXT_HOME_URL . 'assets/corporate.css', array( 'bignxt-nxt' ), BIGNXT_HOME_VER );
			wp_enqueue_script( 'bignxt-stack', BIGNXT_HOME_URL . 'assets/corporate.js', array( 'bignxt-home' ), BIGNXT_HOME_VER, true );
		}
		if ( 'bignxt-pay-2026' === bignxt_home_slug() ) {
			wp_enqueue_style( 'bignxt-stack', BIGNXT_HOME_URL . 'assets/corporate.css', array( 'bignxt-nxt' ), BIGNXT_HOME_VER );
			wp_enqueue_style( 'bignxt-pay', BIGNXT_HOME_URL . 'assets/pay.css', array( 'bignxt-stack' ), BIGNXT_HOME_VER );
		}
	},
	9999
);

/**
 * Corporate proposal requests, emailed to contact@bignxt.com (change with the bignxt_proposal_to filter).
 * No nonce: the page is served from a full-page cache and the form only sends a fixed-recipient email.
 */
function bignxt_proposal() {
	$in    = wp_unslash( $_POST );
	$field = function ( $k, $max = 150 ) use ( $in ) {
		$v = isset( $in[ $k ] ) && is_string( $in[ $k ] ) ? $in[ $k ] : '';
		return substr( sanitize_text_field( $v ), 0, $max );
	};
	$area  = function ( $k ) use ( $in ) {
		$v = isset( $in[ $k ] ) && is_string( $in[ $k ] ) ? $in[ $k ] : '';
		return substr( sanitize_textarea_field( $v ), 0, 4000 );
	};
	if ( '' !== $field( 'website' ) ) {
		wp_send_json_success();
	}
	$email = sanitize_email( $field( 'email' ) );
	$rate  = 'bignxt_prop_' . md5( isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '' );
	$count = (int) get_transient( $rate );
	if ( ! is_email( $email ) || '' === $field( 'name' ) || '' === $field( 'company' ) || $count >= 5 ) {
		wp_send_json_error( null, 400 );
	}
	set_transient( $rate, $count + 1, HOUR_IN_SECONDS );
	$body = implode(
		"\n",
		array( 'Name: ' . $field( 'name' ), 'Email: ' . $email, 'Company: ' . $field( 'company' ), 'People to train: ' . $field( 'size' ), '', $area( 'need' ), '', 'Plan:', $area( 'modules' ) )
	);
	$sent = wp_mail( apply_filters( 'bignxt_proposal_to', 'contact@bignxt.com' ), 'Corporate training: ' . $field( 'company' ), $body, array( 'Reply-To: ' . $email ) );
	$sent ? wp_send_json_success() : wp_send_json_error( null, 500 );
}
add_action( 'admin_post_nopriv_bignxt_proposal', 'bignxt_proposal' );
add_action( 'admin_post_bignxt_proposal', 'bignxt_proposal' );

/** Footer newsletter sign-ups, emailed to contact@bignxt.com (change with the bignxt_subscribe_to filter). */
function bignxt_subscribe() {
	$in    = wp_unslash( $_POST ); // phpcs:ignore WordPress.Security.NonceVerification -- cached pages; fixed-recipient email only.
	$email = isset( $in['email'] ) && is_string( $in['email'] ) ? sanitize_email( substr( $in['email'], 0, 150 ) ) : '';
	if ( ! empty( $in['website'] ) ) {
		wp_send_json_success();
	}
	$rate  = 'bignxt_sub_' . md5( isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '' );
	$count = (int) get_transient( $rate );
	if ( ! is_email( $email ) || $count >= 5 ) {
		wp_send_json_error( null, 400 );
	}
	set_transient( $rate, $count + 1, HOUR_IN_SECONDS );
	$sent = wp_mail( apply_filters( 'bignxt_subscribe_to', 'contact@bignxt.com' ), 'Newsletter sign-up', 'Please add ' . $email . ' to the BIGNxt newsletter (intake dates, programme news and career advice).', array( 'Reply-To: ' . $email ) );
	$sent ? wp_send_json_success() : wp_send_json_error( null, 500 );
}
add_action( 'admin_post_nopriv_bignxt_subscribe', 'bignxt_subscribe' );
add_action( 'admin_post_bignxt_subscribe', 'bignxt_subscribe' );

/*
 * Pay Fees page and WooCommerce checkout.
 * Fees are WooCommerce products in the product category with the slug "fees" (virtual, sold individually).
 * Card, Tabby and Tamara come from their own WooCommerce payment plugins; this code only lists and links to them.
 */

/** Enabled WooCommerce payment gateways, id => gateway. */
function bignxt_pay_gateways() {
	$out = array();
	if ( function_exists( 'WC' ) && WC()->payment_gateways() ) {
		foreach ( WC()->payment_gateways()->payment_gateways() as $id => $gateway ) {
			if ( isset( $gateway->enabled ) && 'yes' === $gateway->enabled ) {
				$out[ $id ] = $gateway;
			}
		}
	}
	return $out;
}

/** Which kinds of payment are switched on: 'card' and/or the instalment providers by name. */
function bignxt_pay_kinds() {
	$kinds = array( 'card' => false, 'split' => array() );
	foreach ( array_keys( bignxt_pay_gateways() ) as $id ) {
		if ( false !== stripos( $id, 'tabby' ) ) {
			$kinds['split']['tabby'] = 'Tabby';
		} elseif ( false !== stripos( $id, 'tamara' ) ) {
			$kinds['split']['tamara'] = 'Tamara';
		} elseif ( ! in_array( $id, array( 'bacs', 'cheque', 'cod' ), true ) ) {
			$kinds['card'] = true;
		}
	}
	$kinds['split'] = array_values( $kinds['split'] );
	return $kinds;
}

function bignxt_pay_cv() {
	return '<svg class="cv" viewBox="0 0 259 234" aria-hidden="true"><use href="#bn-cv"/></svg>';
}

/** Fee cards: published products in the "fees" category, in menu order. */
function bignxt_pay_fees() {
	$items = function_exists( 'wc_get_products' ) ? wc_get_products(
		array(
			'status'   => 'publish',
			'category' => array( 'fees' ),
			'limit'    => 24,
			'orderby'  => 'menu_order',
			'order'    => 'ASC',
		)
	) : array();
	$items = array_filter(
		$items,
		function ( $p ) {
			return $p->is_purchasable() && $p->is_in_stock();
		}
	);
	if ( ! $items ) {
		echo '<p class="soon">Online payment is opening soon. Until then, <a href="' . esc_url( home_url( '/contact-us/' ) ) . '">contact admissions</a> for a payment link.</p>';
		return;
	}
	$split = bignxt_pay_kinds()['split'];
	echo '<ul class="fees">';
	foreach ( $items as $p ) {
		$url  = add_query_arg(
			array(
				'add-to-cart' => $p->get_id(),
				'bn_pay'      => 1,
			),
			wc_get_checkout_url()
		);
		$desc = wp_strip_all_tags( $p->get_short_description() );
		echo '<li class="fee"><h3>' . esc_html( $p->get_name() ) . '</h3>';
		echo $desc ? '<p>' . esc_html( $desc ) . '</p>' : '<p></p>';
		echo '<div class="amt"><b>' . wp_kses_post( wc_price( wc_get_price_to_display( $p ) ) ) . '</b>';
		if ( $split ) {
			echo '<small>or split with ' . esc_html( implode( ' or ', $split ) ) . '</small>';
		}
		echo '</div><a class="btn o" href="' . esc_url( $url ) . '" rel="nofollow">Pay now ' . bignxt_pay_cv() . '</a></li>'; // phpcs:ignore WordPress.Security.EscapeOutput -- fixed SVG.
	}
	echo '</ul>';
}

/** "Ways to pay": only the methods that are switched on (both shown until a gateway is enabled). */
function bignxt_pay_methods() {
	$kinds = bignxt_pay_kinds();
	$none  = ! $kinds['card'] && ! $kinds['split'];
	$names = $kinds['split'] ? implode( ' or ', $kinds['split'] ) : 'Tabby or Tamara';
	echo '<dl>';
	if ( $none || $kinds['card'] ) {
		echo '<div><dt>Card</dt><dd>Pay the full amount by debit or credit card on our bank’s secure payment page.</dd></div>';
	}
	if ( $none || $kinds['split'] ) {
		echo '<div><dt>' . esc_html( $names ) . '</dt><dd>Split the amount into instalments, subject to their eligibility check and terms.</dd></div>';
	}
	echo '</dl>';
}

/** A "Pay now" link replaces whatever was in the cart, so each payment is for one fee. */
add_filter(
	'woocommerce_add_to_cart_validation',
	function ( $ok ) {
		if ( $ok && isset( $_GET['bn_pay'] ) && function_exists( 'WC' ) && WC()->cart ) { // phpcs:ignore WordPress.Security.NonceVerification -- read-only flag.
			WC()->cart->empty_cart();
		}
		return $ok;
	},
	1
);

/** Show AED as "AED" rather than the Arabic symbol. */
add_filter(
	'woocommerce_currency_symbol',
	function ( $symbol, $currency ) {
		return 'AED' === $currency ? 'AED' : $symbol;
	},
	10,
	2
);

/** Optional application or student ID, so payments can be matched to a student. */
add_action(
	'woocommerce_init',
	function () {
		if ( function_exists( 'woocommerce_register_additional_checkout_field' ) ) { // Block checkout, WooCommerce 8.9+.
			woocommerce_register_additional_checkout_field(
				array(
					'id'       => 'bignxt/student-id',
					'label'    => 'Application or student ID',
					'location' => 'order',
					'type'     => 'text',
					'required' => false,
				)
			);
		}
	}
);
add_filter(
	'woocommerce_checkout_fields',
	function ( $fields ) { // Classic checkout.
		$fields['order']['bignxt_student_id'] = array(
			'label'    => 'Application or student ID (optional)',
			'required' => false,
			'class'    => array( 'form-row-wide' ),
			'priority' => 5,
		);
		return $fields;
	}
);
add_action(
	'woocommerce_checkout_create_order',
	function ( $order, $data ) {
		if ( ! empty( $data['bignxt_student_id'] ) ) {
			$order->update_meta_data( '_bignxt_student_id', substr( sanitize_text_field( $data['bignxt_student_id'] ), 0, 60 ) );
		}
	},
	10,
	2
);
add_action(
	'woocommerce_admin_order_data_after_billing_address',
	function ( $order ) {
		$id = $order->get_meta( '_bignxt_student_id' );
		if ( $id ) {
			echo '<p><strong>Application or student ID:</strong> ' . esc_html( $id ) . '</p>';
		}
	}
);

/** BIGNxt colours on the checkout and cart pages. */
add_action(
	'wp_enqueue_scripts',
	function () {
		if ( function_exists( 'is_checkout' ) && ( is_checkout() || is_cart() ) ) {
			wp_enqueue_style( 'bignxt-checkout', BIGNXT_HOME_URL . 'assets/checkout.css', array(), BIGNXT_HOME_VER );
		}
	},
	10000
);
