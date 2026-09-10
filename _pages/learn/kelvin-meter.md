---
layout: article
permalink: /learn/kelvin-meter/
title: "What is a Kelvin meter? (And how to use your phone as one)"
seo_title: "Kelvin Meter: What It Is & How to Use One | KEV"
kicker: "Reference"
summary: "A Kelvin meter reads the colour temperature of light so you can dial it straight into a camera. What they cost, how they differ from a light meter, and how a phone does the same job."
image: "/assets/og/kelvin-meter.png"
published: 2026-09-10
updated: 2026-09-10
read_time: 7
howto:
  name: "How to use a Kelvin meter"
  description: "Read the colour temperature of a light source in Kelvin and set it as a manual white balance on any camera."
  steps:
    - name: "Put the meter in the subject's light"
      text: "Hold the meter, or your phone running a Kelvin meter app, where the subject is. The same light that falls on the subject has to fall on the sensor, or you are measuring the wrong source."
    - name: "Aim at the dominant source"
      text: "Point the sensor at the light that is actually shaping the shot - the key, not the room. If two sources compete, meter each one separately and note both numbers."
    - name: "Read Kelvin and tint"
      text: "Take the Kelvin figure and, if the meter reports it, the magenta/green tint. Kelvin alone will not neutralise a green fluorescent or a cheap LED."
    - name: "Enter both in the camera"
      text: "Switch the camera off Auto WB, choose the manual Kelvin (K) mode, and enter the metered value. Enter the tint too if the body exposes a CC or magenta/green field."
    - name: "Verify on a known neutral"
      text: "Shoot a test frame of a grey card or a person's skin, confirm it reads neutral, and lock the white balance for the rest of the setup."
faqs:
  - q: "What is a Kelvin meter?"
    a: "A Kelvin meter is an instrument that measures the colour temperature of light and reports it in Kelvin, so you can set a camera's white balance to match. Dedicated hardware colour meters like the Sekonic C-700R-U cost $1,000-$2,500. A calibrated phone app such as KEV does the same core job using the iPhone camera for $2.99."
  - q: "Is a Kelvin meter the same as a light meter?"
    a: "No. A light meter measures the quantity of light and tells you an exposure - aperture, shutter and ISO. A Kelvin meter, properly called a colour meter, measures the colour of light and tells you a colour temperature and tint. Some instruments do both; most do one or the other. KEV is a colour meter."
  - q: "How do I test the Kelvin of a light?"
    a: "Hold the meter in the light you want to test with the sensor pointed at the source, and read the Kelvin value. With a phone, open a Kelvin meter app like KEV, aim the rear camera at the bulb, panel or window, and read the live figure. Meter each source separately when a room has more than one."
  - q: "Is there a Kelvin meter app for iPhone?"
    a: "Yes. KEV reads colour temperature in Kelvin plus magenta/green tint in real time through the iPhone or iPad camera, with no external sensor. It was calibrated against a Sekonic C-700R-U SpectroMaster and is a one-time $2.99 purchase."
  - q: "How accurate is a phone Kelvin meter compared to a Sekonic?"
    a: "A calibrated phone app typically lands within 100-300K of a hardware SpectroMaster under normal continuous lighting, against roughly +/-50K for the hardware. A few hundred Kelvin is below the threshold most people can see in a finished grade, which is why phone meters are enough for the large majority of photo and video work."
  - q: "Can I check my camera's Kelvin setting is right?"
    a: "Meter the light, dial the metered Kelvin into the camera, then photograph a grey card. In the histogram or on a scope, the red, green and blue channels should sit on top of each other. If red runs high the camera Kelvin is set too warm; if blue runs high it is set too cool."
related:
  - { url: "/learn/what-does-5500k-mean/", kicker: "Reference", title: "What does 5500K mean? The Kelvin scale explained" }
  - { url: "/learn/light-meter-app-vs-sekonic/", kicker: "Comparison", title: "Light meter app vs Sekonic: do you still need hardware?" }
  - { url: "/learn/color-temperature-chart/", kicker: "Reference", title: "Colour temperature chart: every common light source" }
---

A **Kelvin meter** is an instrument that tells you the colour of the light you are standing in, as a number. Point it at a light source, read something like `3180K`, type `3180` into your camera, and white things in the shot render white. That is the whole job.

The confusing part is the name. Almost nobody sells a product called a "Kelvin meter" - the industry calls them **colour meters** or **colour temperature meters**. If you have searched for a Kelvin meter, a Kelvin reader or a Kelvin tester and found nothing but thermometers, that is why.

## Kelvin meter vs light meter - they are not the same tool

These get used interchangeably and they measure completely different things.

| | Light meter | Kelvin / colour meter |
|---|---|---|
| Measures | How much light | What colour the light is |
| Reports | f-stop, shutter, ISO, EV | Kelvin, tint, sometimes CRI |
| Answers | "Is this exposed correctly?" | "What white balance do I set?" |
| Classic example | Sekonic L-858D | Sekonic C-700R-U |
| Fixes | Blown highlights, muddy shadows | Orange faces, green skin |

A light meter will happily tell you a perfectly exposed frame is a perfectly exposed frame while everyone in it looks jaundiced. Exposure and colour are separate problems and they need separate readings.

**[KEV]({{ site.appstore_link }}) is a colour meter**: it reports Kelvin and magenta/green tint, not exposure.

{% include diagrams/meter-types.svg %}

## What a Kelvin meter actually measures

Colour temperature comes from a physics idea called a black-body radiator. Heat an ideal object and it glows - dull red first, then orange, then white, then blue. The temperature in Kelvin at which it glows a given colour is the name we give that colour of light.

So a candle sits near 1800K, a tungsten bulb near 2900K, midday sun near 5500K, and open shade up past 7500K. It runs backwards from how people talk: **low Kelvin is warm, high Kelvin is cool.**

Real lights are not black bodies. An LED panel does not glow because it is hot; it emits a spiky, engineered spectrum that only approximates a warm or cool white. A colour meter deals with this by reporting **correlated colour temperature** - the black-body temperature the light most closely resembles - plus a **tint** value for how far off the black-body curve it sits on the magenta/green axis.

That second number is the one people forget, and it is why a light can read a perfectly reasonable 4100K and still make skin look ill. [Tint is a separate axis from Kelvin](/learn/tint-vs-kelvin/) and it needs its own correction.

## What hardware Kelvin meters cost

| Instrument | Approx. price | Reads |
|---|---|---|
| Sekonic C-700R-U SpectroMaster | ~$1,500 | Kelvin, tint, CRI, TLCI, SSI, full spectrum |
| Sekonic C-800 | ~$1,600 | As above, wider spectral range |
| Kenko KCM-3100 | ~$900 | Kelvin, tint (three-sensor, not spectral) |
| UPRtek CV600 | ~$1,200 | Kelvin, tint, CRI, spectrum |
| Phone app (KEV) | $2.99 | Kelvin, tint |

The gap between $900 and $3 is not a trick. Hardware meters use a calibrated photodetector array behind a diffusion dome and ship with a certificate; a phone infers colour temperature from a camera sensor that was designed to take pictures. What has changed is that the inference got good enough - a calibrated app now lands within a few hundred Kelvin, which is under the threshold most people can see in a finished image.

The [full comparison is here](/learn/light-meter-app-vs-sekonic/), including where the hardware still genuinely wins.

## Using your phone as a Kelvin meter

1. Install **[KEV - White Balance Meter AI]({{ site.appstore_link }})** on your iPhone or iPad.
2. Stand where the subject stands.
3. Point the rear camera at the light that is shaping the shot.
4. Read the Kelvin value and the tint from the live preview.
5. Enter both in the camera's manual white balance.

<div class="kelvin-scale">
	<div class="bar"></div>
	<div class="labels"><span>2800K</span><span>4000K</span><span>5500K</span><span>6500K+</span></div>
</div>

KEV was calibrated against a Sekonic C-700R-U SpectroMaster, runs on iPhone, iPad and Apple Watch, and is a one-time purchase with no subscription. The [step-by-step version of this workflow](/learn/how-to-measure-color-temperature-iphone/) covers cross-checking the reading.

## Metering a room with more than one light

Most rooms have several sources and they rarely agree. A single reading averaged across all of them gives you a number that matches nothing in the frame.

Meter them one at a time instead:

- **Key light.** This is the reading you set the camera to. Get close enough that the key fills the meter's view and other sources are not spilling in.
- **Practicals.** Lamps, sconces, screens. Note the number. If a practical is more than roughly 800K from the key it will read as a visibly coloured object rather than as white light - sometimes exactly what you want.
- **Ambient / window.** Daylight through a window can run 6000-7500K against a 3200K interior. That is a 4000K spread; no single white balance covers it.
- **Bounce.** Measure the light coming *off* the bounce surface, not the light going into it. A white ceiling is neutral; a cream one adds a few hundred Kelvin of warmth, and a wooden floor can add a thousand.

Then decide: gel the odd ones to match, replace the bulbs, or pick a compromise Kelvin and accept that one source will skew.

## Reading the number correctly

A few things throw a Kelvin reading, hardware or phone:

- **Metering the wrong direction.** Pointing at the subject gives a reflected reading coloured by whatever the subject is made of. A red brick wall will drag the number warm. Point at the source, or at a neutral surface in the source's light.
- **Metering through glass or a filter.** Window glass, a lens filter and a phone case all tint the reading. Take the case off.
- **Very low light.** Below roughly 10 lux, both sensor types get noisy and the reading wanders. If the figure will not settle, add light or accept a wider margin.
- **Flicker.** Cheap LEDs and fluorescents pulse at mains frequency. A camera-based meter samples across frames, so the reading may drift a little; take the median of several seconds rather than the first number you see.
- **HMI warm-up.** An HMI can shift 400K in its first few minutes. Meter it hot, not cold.

## The reading only helps if you use it

Metering is the easy half. The number is worth nothing until it is in the camera:

1. Camera off **Auto WB** - AWB re-guesses every frame and your cuts will not match.
2. White balance mode to **K** or **Custom**.
3. Enter the metered Kelvin.
4. Enter the tint, if the body has a CC or magenta/green field. Cinema and Blackmagic bodies do; most stills bodies do not, in which case note the tint and correct it in the grade.
5. Shoot a grey card or a hand, confirm neutral, and **lock it** for the setup.

The [per-brand menu paths](/learn/how-to-set-white-balance-camera/) - Canon, Sony, Nikon, Blackmagic, ARRI - are in the camera guide.

## Do you need one?

If you shoot anything where colour has to match - two cameras on the same interview, a product against a white sweep, a scene cut together from takes shot an hour apart - then yes, you need a colour temperature reading from something. Whether that something costs $1,500 or $3 depends on how tight the tolerance is.

For nearly everyone the phone is the right answer, for an unglamorous reason: it is the meter you will actually have with you.

[Get KEV on the App Store →]({{ site.appstore_link }})
