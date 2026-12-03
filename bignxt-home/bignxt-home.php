<?php
/**
 * Plugin Name: BIGNxt Home
 * Description: Adds three BIGNxt Home page templates (standard, single colour, multi colour). Choose one on any page under Page Attributes > Template. Deactivate to roll back.
 * Version: 1.4.0
 * Requires PHP: 7.4
 * License: GPL-2.0-or-later
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'BIGNXT_HOME_VER', '1.4.0' );
define( 'BIGNXT_HOME_URL', plugin_dir_url( __FILE__ ) );

/** Template slug => array( label, theme class ). */
function bignxt_home_designs() {
	return array(
		'bignxt-home-2026'        => array( 'BIGNxt Home: Standard', '' ),
		'bignxt-home-2026-single' => array( 'BIGNxt Home: Single colour', 'mono' ),
		'bignxt-home-2026-multi'  => array( 'BIGNxt Home: Multi colour', 'multi' ),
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
		return bignxt_home_active() ? __DIR__ . '/template-home.php' : $template;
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
	},
	9999
);
