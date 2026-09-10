---
layout: page
title: Learn
seo_title: "White Balance, Kelvin & Light Meter Guides | KEV"
include_in_header: false
permalink: /learn/
description: "Plain-English guides on white balance, color temperature, the Kelvin scale, tint and using your iPhone as a light meter."
image: "/assets/og/learn.png"
---

<section class="section" style="padding: 24px 0 80px;">
	<div class="wrap">
		<header style="max-width:720px;margin:0 auto 40px;text-align:center;">
			<span class="kicker" style="color:var(--accent);font-weight:800;font-size:14px;letter-spacing:0.08em;text-transform:uppercase;">Learn</span>
			<h1 style="font-size:clamp(34px,5vw,46px);letter-spacing:-0.02em;margin:12px 0 14px;">White balance, Kelvin &amp; light - explained.</h1>
			<p style="font-size:18px;color:var(--muted);line-height:1.55;">Plain-English guides for photographers, videographers and gaffers. Learn what color temperature really means, how to set white balance on any camera, and how to meter light with just your iPhone.</p>
		</header>
		<div class="learn-grid">
			<a class="learn-card" href="/learn/how-to-measure-color-temperature-iphone/" target="_self">
				<span class="kicker">How-to</span>
				<h3>How to measure color temperature with your iPhone</h3>
				<p>Step-by-step: meter any scene in Kelvin using your iPhone or iPad. No external sensor required.</p>
				<span class="read">Read guide →</span>
			</a>
			<a class="learn-card" href="/learn/what-is-white-balance/" target="_self">
				<span class="kicker">Basics</span>
				<h3>What is white balance? A filmmaker's guide</h3>
				<p>What white balance actually does, why Auto WB fails on set, and how to nail it in-camera.</p>
				<span class="read">Read guide →</span>
			</a>
			<a class="learn-card" href="/learn/kelvin-meter/" target="_self">
				<span class="kicker">Reference</span>
				<h3>What is a Kelvin meter? And how to use your phone as one</h3>
				<p>Colour meters vs light meters, what the hardware costs, and how to meter a room with mismatched sources.</p>
				<span class="read">Read guide &rarr;</span>
			</a>
			<a class="learn-card" href="/learn/what-does-5500k-mean/" target="_self">
				<span class="kicker">Reference</span>
				<h3>What does 5500K mean? The Kelvin scale explained</h3>
				<p>Tungsten, daylight, shade and LED in Kelvin - with a colour-temperature chart you can actually use.</p>
				<span class="read">Read guide →</span>
			</a>
			<a class="learn-card" href="/learn/how-to-set-white-balance-camera/" target="_self">
				<span class="kicker">How-to</span>
				<h3>How to set white balance on a DSLR or cinema camera</h3>
				<p>Custom WB, Kelvin presets, grey-card workflows - on Canon, Sony, Nikon, BlackMagic and ARRI.</p>
				<span class="read">Read guide →</span>
			</a>
			<a class="learn-card" href="/learn/tint-vs-kelvin/" target="_self">
				<span class="kicker">Explainer</span>
				<h3>Tint vs Kelvin: what's the difference?</h3>
				<p>Why green LEDs and magenta fluorescents wreck colour - and why tint matters as much as Kelvin.</p>
				<span class="read">Read guide →</span>
			</a>
			<a class="learn-card" href="/learn/fix-green-tint-video/" target="_self">
				<span class="kicker">Troubleshooting</span>
				<h3>How to fix a green tint in video and photos</h3>
				<p>Why Kelvin never removes it, which light is causing it, and what to do when the footage is already shot.</p>
				<span class="read">Read guide &rarr;</span>
			</a>
			<a class="learn-card" href="/learn/color-temperature-chart/" target="_self">
				<span class="kicker">Reference</span>
				<h3>Colour temperature chart: every common light source</h3>
				<p>Candle flame to blue sky in Kelvin, split by household, film fixtures and daylight through the day.</p>
				<span class="read">Read guide &rarr;</span>
			</a>
			<a class="learn-card" href="/learn/best-light-meter-app-iphone/" target="_self">
				<span class="kicker">Comparison</span>
				<h3>The best light meter apps for iPhone</h3>
				<p>Exposure meters and colour meters are different tools. Which is which, and how to test one before trusting it.</p>
				<span class="read">Read guide &rarr;</span>
			</a>
			<a class="learn-card" href="/learn/light-meter-app-vs-sekonic/" target="_self">
				<span class="kicker">Comparison</span>
				<h3>Light meter app vs Sekonic: do you still need hardware?</h3>
				<p>When a phone app is enough, and when a $1,500 Sekonic SpectroMaster is worth it.</p>
				<span class="read">Read guide →</span>
			</a>
		</div>
	</div>
</section>

<script type="application/ld+json">
{
	"@context": "https://schema.org",
	"@type": "CollectionPage",
	"name": "KEV Learn - white balance, Kelvin and light meter guides",
	"description": {{ page.description | jsonify }},
	"url": "{{ page.url | absolute_url }}",
	"isPartOf": { "@id": "{{ '/#website' | absolute_url }}" },
	"mainEntity": {
		"@type": "ItemList",
		"itemListOrder": "https://schema.org/ItemListUnordered",
		"numberOfItems": 10,
		"itemListElement": [
			{% assign guides = site.pages | where_exp: "p", "p.layout == 'article'" | sort: "title" %}
			{% for g in guides %}
			{ "@type": "ListItem", "position": {{ forloop.index }},
			  "url": "{{ g.url | absolute_url }}",
			  "name": {{ g.title | jsonify }} }{% unless forloop.last %},{% endunless %}
			{% endfor %}
		]
	}
}
</script>
