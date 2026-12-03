<?php
/**
 * Plugin Name: BIGNxt Home
 * Description: Adds BIGNxt Home page templates (standard, single colour, multi colour) and a Stackable Programmes template. Choose one on any page under Page Attributes > Template. Deactivate to roll back.
 * Version: 1.7.0
 * Requires PHP: 7.4
 * License: GPL-2.0-or-later
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'BIGNXT_HOME_VER', '1.7.0' );
define( 'BIGNXT_HOME_URL', plugin_dir_url( __FILE__ ) );

/** Template slug => array( label, theme class ). */
function bignxt_home_designs() {
	return array(
		'bignxt-home-2026'        => array( 'BIGNxt Home: Standard', '' ),
		'bignxt-home-2026-single' => array( 'BIGNxt Home: Single colour', 'mono' ),
		'bignxt-home-2026-multi'  => array( 'BIGNxt Home: Multi colour', 'multi' ),
		'bignxt-corporate-2026'   => array( 'BIGNxt Stackable Programmes', '' ),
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
		return __DIR__ . ( 'bignxt-corporate-2026' === bignxt_home_slug() ? '/template-corporate.php' : '/template-home.php' );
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
		wp_enqueue_style( 'bignxt-home-fonts', 'https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400..700&family=Instrument+Serif:ital@1&display=swap', array(), null );
		wp_enqueue_style( 'bignxt-home', BIGNXT_HOME_URL . 'assets/home.css', array(), BIGNXT_HOME_VER );
		wp_enqueue_script( 'bignxt-home', BIGNXT_HOME_URL . 'assets/home.js', array(), BIGNXT_HOME_VER, true );
		if ( 'bignxt-corporate-2026' === bignxt_home_slug() ) {
			wp_enqueue_style( 'bignxt-stack', BIGNXT_HOME_URL . 'assets/corporate.css', array( 'bignxt-home' ), BIGNXT_HOME_VER );
			wp_enqueue_script( 'bignxt-stack', BIGNXT_HOME_URL . 'assets/corporate.js', array( 'bignxt-home' ), BIGNXT_HOME_VER, true );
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
