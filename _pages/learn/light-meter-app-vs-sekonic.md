---
layout: article
permalink: /learn/light-meter-app-vs-sekonic/
title: "Light meter app vs Sekonic: do you still need a hardware meter?"
seo_title: "Light Meter App vs Sekonic: Do You Need Hardware? | KEV"
kicker: "Comparison"
summary: "Sekonic spectrometers cost $1,000-$2,500. A phone-based light meter app costs $3. Here's when each is the right call."
image: "/assets/og/light-meter-app-vs-sekonic.png"
published: 2026-06-01
updated: 2026-06-09
read_time: 5
faqs:
  - q: "Is a light meter app on iPhone accurate enough for video?"
    a: "For most photo and video work, yes. Apps like KEV that are calibrated against a Sekonic SpectroMaster deliver readings within 100-300K of the hardware meter under typical conditions. For high-end cinema work you may still want a hardware meter for the last few percent."
  - q: "Can a phone replace a Sekonic light meter?"
    a: "For colour temperature and white balance, a calibrated iPhone app gets you 90%+ of the precision at a fraction of the price. For incident-light exposure metering on film cameras or large strobes, a hardware Sekonic is still more accurate because it uses a dedicated lumisphere sensor."
  - q: "Why is a Sekonic so expensive?"
    a: "Sekonic meters use specialised photodetectors, optical filters and calibrated spectrometers. They are precision instruments built for film and high-end cinema where colour accuracy is non-negotiable. The Sekonic C-700R-U SpectroMaster retails around $1,500."
  - q: "What's the best free or cheap light meter for iPhone?"
    a: "There is no truly accurate free light meter on the App Store - most free apps are inaccurate. KEV is a one-time purchase ($2.99), calibrated against a Sekonic SpectroMaster, and is rated 4.6★ from 1,200+ App Store ratings on 92,000+ downloads. For exposure metering, Cine Meter II and Lightme are also reputable."
related:
  - { url: "/learn/how-to-measure-color-temperature-iphone/", kicker: "How-to", title: "How to measure color temperature with your iPhone" }
  - { url: "/learn/how-to-set-white-balance-camera/", kicker: "How-to", title: "How to set white balance on a DSLR or cinema camera" }
  - { url: "/learn/kelvin-meter/", kicker: "Reference", title: "What is a Kelvin meter? And how to use your phone as one" }
  - { url: "/learn/best-light-meter-app-iphone/", kicker: "Comparison", title: "The best light meter apps for iPhone" }
---

A Sekonic C-700R-U SpectroMaster Colour Meter costs around **$1,500**. A calibrated light meter app for iPhone costs **$3**. The hardware is more accurate. The phone is in your pocket. So which one should you actually use?

## Short answer

| You are... | Use |
|---|---|
| A photographer, videographer or content creator | **A phone app** (e.g. KEV) |
| A gaffer, DP or 1st AC on a feature | **Both** - phone for fast checks, Sekonic for hero shots |
| A studio shooting catalog / e-commerce | **A grey-card workflow + a meter** |
| Shooting film | **Sekonic** for exposure, phone for colour temp |
| Anyone who's never owned a meter | **Start with a phone app** |

## What each one is good at

### Phone-based light meter app

A modern phone camera + AI can read colour temperature surprisingly well. Apps like [KEV - White Balance Meter AI]({{ site.appstore_link }}) use the iPhone's rear camera, analyse the live preview, and output **Kelvin + magenta/green tint** in real time.

**Strengths**

- Always in your pocket.
- One-time purchase (KEV is $2.99) - no subscriptions.
- Reads tint, not just Kelvin.
- Updates live as you move - good for chasing magic hour.
- Calibrated against a Sekonic (in KEV's case, the C-700R-U).
- Works on iPad and Apple Watch too.

**Weaknesses**

- Accuracy depends on your iPhone model.
- It uses the camera sensor, not a calibrated spectrometer.
- No incident-light dome - it's a reflected reading by nature.
- Battery on your phone, not on a dedicated device.

### Hardware meter (Sekonic, Kenko, etc.)

A pro spectrometer is a *measurement instrument*. It has a calibrated optical sensor under a diffusion dome, filters for spectrum sampling, and ships with a calibration certificate.

**Strengths**

- Lab-grade accuracy (typically ±50K).
- Reads CRI, TLCI, R9 and full SPD spectrum.
- Doesn't drift across phone models or OS updates.
- Trusted on union sets.

**Weaknesses**

- $1,000 - $2,500.
- Another bag in the kit.
- Battery to charge, firmware to update.
- Overkill for 95% of working photographers.

## When the app is enough

For most situations, an iPhone-based meter is genuinely enough:

- Wedding, event and lifestyle photography
- YouTube and short-form video
- Indie filmmaking and music videos
- Real-estate, interiors, product
- Content creation, podcast video, interviews
- Setting white balance for tonight's vlog

In all of those, you need a *number* you can dial into the camera. KEV gives you one accurate to within a few hundred Kelvin, which is well inside the difference your eye can perceive in the final image.

## When the Sekonic still wins

- **Studio strobes and HMI flicker testing.** Hardware meters can sample shutter-speed-relevant exposure timing; a camera-based app can't.
- **Spectral data (CRI, R9, TLCI).** If you're vetting lights for purchase or set, the SPD chart on a SpectroMaster is irreplaceable.
- **Union features and broadcast.** Some production environments require certified meters.
- **Incident light exposure on film stock.** Reciprocity and dome metering matter more.

## How a phone meter actually works

Worth understanding, because it explains exactly where the accuracy comes from and where it goes.

A Sekonic SpectroMaster splits incoming light across a diffraction grating onto a photodiode array, sampling the spectrum in nanometre-wide slices. From that spectral power distribution it computes correlated colour temperature, tint, CRI and everything else directly. It is a measurement instrument with a calibration certificate.

A phone has no spectrometer. It has a camera sensor with a Bayer filter - three broad, overlapping colour channels rather than a fine spectral sweep. An app reads the raw channel ratios before the camera pipeline applies its own white balance, then maps those ratios to a colour temperature. That mapping is where calibration lives: [KEV]({{ site.appstore_link }}) was built by metering known sources with a Sekonic C-700R-U and fitting the phone's response to the hardware's readings.

Three consequences follow:

- **Accuracy is best where the calibration data was densest** - normal continuous lighting, roughly 2500 - 8000K. Exotic sources at the edges drift further.
- **It cannot distinguish spectra that produce the same channel ratios.** Two lights that look identical to three broad sensors but differ sharply in spectrum will meter the same. A spectrometer sees the difference immediately.
- **It depends on the phone.** Sensor and colour filter response differ between iPhone generations, and the calibration has to account for each.

None of this makes a phone meter a toy. It makes it an instrument with a known operating envelope - which is true of the Sekonic as well, just a wider one.

## The honest accuracy numbers

| | Typical error | Where it degrades |
|---|---|---|
| Sekonic C-700R-U | ~&plusmn;50K | Very low light; extreme sources |
| Kenko KCM-3100 | ~&plusmn;100K | Narrow-band LEDs |
| Calibrated phone app | ~100 - 300K | Below 10 lux; heavy flicker; deep saturated casts |
| Uncalibrated free app | 500 - 1500K+ | Almost everywhere |

For context, most people cannot see a 200K difference in a finished image without a side-by-side reference. Below about 100K it is invisible even then. That is the whole argument for phone meters: the error is real, and it usually sits under the perceptual threshold.

The gap that matters is not hardware versus phone. It is **calibrated versus not**. A free light meter app that was never metered against a reference can be a thousand Kelvin out and will still display three confident digits.

{% include diagrams/meter-accuracy.svg %}

## Testing any meter before you trust it

Ten minutes, no equipment beyond what you have:

1. **Meter a known source.** A 5500K daylight LED panel or a camera flash. A calibrated meter should land within a couple hundred Kelvin of the marked value.
2. **Meter the same source three times**, moving between reads. Spread should be small. A meter that wanders 500K on an unchanging light is not measuring, it is guessing.
3. **Check the ends.** A tungsten bulb (~2900K) and open north sky (~7500K). Errors often grow at the extremes even when the middle looks fine.
4. **Confirm against a grey card.** Meter, dial the value into the camera, shoot the card, check the histogram. Equal RGB means the meter and camera agree - which is what you actually care about.
5. **Repeat after a phone or OS update.** Rare, but camera pipeline changes have shifted app readings before.

Step 4 is the important one. The number is not the goal; a neutral frame is. A meter that reads 200K "wrong" but produces neutral files on your camera is more useful than one that is laboratory-correct and does not.

## What it costs per use

| | Sekonic C-700R-U | KEV on a phone |
|---|---|---|
| Purchase | ~$1,500 | $2.99 |
| Extra to carry | 250g, own case | Nothing |
| Battery | Charge before the shoot | Shares the phone's |
| Cost over 200 shoot days | ~$7.50/day | ~$0.015/day |
| Days you have it on you | The ones you remembered | All of them |

That last row is the real argument. A meter left at home has infinite error.

## How to think about the trade-off

If your work hangs on white balance being *exactly* right - say, a $30K product shoot or a feature film day - the Sekonic earns its keep. For everyone else, the iPhone in your pocket is the meter you'll actually use, and the meter you'll actually use beats the one sitting at home.

## The hybrid workflow

The realistic answer is **both**.

- Carry [KEV]({{ site.appstore_link }}) on your phone all day.
- Use it for every shot.
- Keep a hardware Sekonic in the bag for the moments where ±50K matters: hero shots, multi-cam sync, gel selection, product, VFX plates.

You'll meter 100x more often, your colour will land 95% more consistent, and you'll only crack the Sekonic open when you really need it.

[Get KEV on the App Store →]({{ site.appstore_link }})
