---
layout: article
permalink: /learn/fix-green-tint-video/
title: "How to fix a green tint in video and photos"
seo_title: "How to Fix Green Tint in Video & Photos | KEV"
kicker: "Troubleshooting"
summary: "Green skin, green whites, a green cast you cannot white-balance away. Why it happens, how to fix it on set, and what to do when the footage is already shot."
image: "/assets/og/fix-green-tint-video.png"
published: 2026-09-10
updated: 2026-09-10
read_time: 7
howto:
  name: "How to fix a green tint in footage"
  description: "Diagnose and remove a green colour cast caused by fluorescent or LED lighting, either on set or in the grade."
  steps:
    - name: "Confirm it is tint, not Kelvin"
      text: "Look at a neutral object in the frame. If it reads too orange or too blue, that is a Kelvin problem. If it reads green or magenta while the warm/cool balance looks right, that is tint, and changing the Kelvin value will not fix it."
    - name: "Find the source that is doing it"
      text: "Switch lights off one at a time. Fluorescent tubes, cheap LED panels and older bulbs are the usual offenders. Meter each source separately rather than the room as a whole."
    - name: "Correct at the light where you can"
      text: "Put a minus-green gel on the offending source, or dial magenta into a bi-colour panel. Fixing the light fixes it for every camera pointed at the scene."
    - name: "Otherwise correct in the camera"
      text: "Enter magenta tint in the camera's CC or magenta/green field. Cinema and Blackmagic bodies expose it; most stills bodies do not, in which case note the value and correct in the grade."
    - name: "Verify against a neutral"
      text: "Shoot a grey card and check the RGB channels on a scope or histogram. They should sit on top of each other. Trusting your eye here is unreliable because eyes adapt to a cast within seconds."
faqs:
  - q: "Why does my video look green?"
    a: "Almost always because a fluorescent tube or a cheap LED is lighting the scene. Those sources emit a spiky spectrum weighted toward green, and no Kelvin setting corrects for it, because Kelvin only describes the warm/cool axis. The fix is magenta tint, either gelled onto the light or dialled into the camera."
  - q: "How do I get rid of a green tint in my footage?"
    a: "Add magenta on the tint axis, not on the Kelvin axis. On set, put a minus-green gel on the offending light or dial magenta into the camera's CC field. In post, use the Tint control in Resolve or Lightroom, sampling a known neutral in the frame rather than eyeballing it."
  - q: "Why do LED lights make everything look green?"
    a: "Inexpensive white LEDs are blue emitters coated in phosphor. The phosphor fills in the rest of the spectrum unevenly, leaving a peak in the green region and a shortfall in deep red. The result meters at a plausible colour temperature while still rendering skin green."
  - q: "Can white balance fix a green tint?"
    a: "Only if your camera lets you set tint separately from Kelvin. White balance has two axes. The Kelvin control moves the image orange to blue; the tint control moves it green to magenta. Setting Kelvin alone leaves the green untouched."
  - q: "Why does my skin look green on camera but fine in person?"
    a: "Your eyes chromatically adapt within a few seconds and discount the cast. The sensor does not. This is also why you cannot judge tint by looking at the room, and why a meter or a grey card is worth the ten seconds."
  - q: "How do I fix a green tint in DaVinci Resolve?"
    a: "Use the Tint control in the primaries, and remember Resolve's sign is opposite to most camera bodies: positive tint adds magenta. If only part of the frame is green, typically a fluorescent background behind a correctly lit subject, qualify or window that region rather than correcting globally, or you will push the subject magenta while fixing the background."
related:
  - { url: "/learn/tint-vs-kelvin/", kicker: "Explainer", title: "Tint vs Kelvin: what's the difference?" }
  - { url: "/learn/kelvin-meter/", kicker: "Reference", title: "What is a Kelvin meter? And how to use your phone as one" }
---

Green skin. Green whites. A cast that survives every white balance preset you try. This is the single most common colour problem in interior video, and it happens because **the control you are reaching for is the wrong axis**.

## Why Kelvin will never fix it

White balance has two independent axes:

- **Kelvin** moves the image orange to blue.
- **Tint** moves the image green to magenta.

A green cast lives entirely on the second one. You can sweep the Kelvin slider from 2000K to 10000K and watch the image go from orange to blue while staying just as green the whole way. There is no value that removes it, because green is not on that axis at all.

{% include diagrams/tint-kelvin-plane.svg %}

The [full explanation of the two axes is here](/learn/tint-vs-kelvin/). For now: if a neutral object in your frame reads green while the warm/cool balance looks about right, stop touching Kelvin.

## What is actually causing it

Nearly always one of these:

**Fluorescent tubes.** A fluorescent works by exciting phosphor with UV. The phosphor emits in narrow spikes rather than a smooth spectrum, and the strongest spike sits in the green region around 545 nm. Older and cheaper tubes are worse.

**Inexpensive white LEDs.** A white LED is usually a blue emitter with a phosphor coating filling in the rest. The fill is uneven: strong through green and yellow, weak in deep red. That is also why an LED can score a respectable CRI and still render a red jumper as brown.

**Sodium and mercury vapour street lights.** Extreme cases. Mercury vapour in particular is aggressively green and effectively uncorrectable.

**A bi-colour panel with its tint dial off zero.** Easy to knock and easy to miss.

**Bounce off a green surface.** Foliage outside a window, a painted wall, a grass field. The light was neutral before it hit the surface.

## Diagnose it in thirty seconds

Turn the lights off one at a time and watch the monitor. The offender is usually obvious as soon as it goes dark.

If several sources are on and you cannot kill them individually, meter each one instead. Point a [Kelvin and tint meter](/learn/kelvin-meter/) at each source in turn and note both numbers. A source reading a large green tint value is your problem, even if its Kelvin looks fine.

Do not try to judge this by eye. Chromatic adaptation means your visual system discounts a consistent cast within a few seconds of walking into the room. The camera has no such mechanism. That gap is precisely why footage looks worse than the room did.

## Fix it at the light - the good option

Correcting the source fixes it for every camera pointed at the scene, and it means you are not spending dynamic range on a correction later.

| Gel | Use when |
|---|---|
| Full Minus Green | Older fluorescent tubes, strong cast |
| 1/2 Minus Green | Cheap LED panels, modern tubes |
| 1/4 Minus Green | Good LEDs that still skew a little |
| 1/8 Minus Green | Final match between two nearly-identical sources |

A Minus Green gel looks magenta - the name says what it takes out of the light, not what colour the sheet is. It is sometimes catalogued as 3308.

Other options at the source:

- **Swap the bulbs.** For a scene shot over several days, buying six matched high-CRI bulbs is cheaper than gelling and re-gelling.
- **Dial magenta on a bi-colour panel.** Most modern panels have a green/magenta control alongside the Kelvin one.
- **Turn it off and light it yourself.** Frequently the fastest answer for the overhead tubes in an office.

## Fix it in the camera - the fast option

If you cannot reach the light, put the correction in the body.

1. Meter the dominant source and note the tint value.
2. Find the camera's tint field: **CC** on Canon and ARRI, **G/M** on Sony, the **A-B / G-M** grid on Nikon and Fujifilm, **Tint** on Blackmagic.
3. Dial magenta until a grey card reads neutral on a scope.

Watch the sign. Positive means green on most camera bodies and magenta in Resolve and Lightroom, so a value copied straight from the grade into the camera doubles the error instead of removing it.

Most stills bodies expose no tint field at all. In that case, note the number and fix it in the grade - but shoot a grey card first so the colourist has a reference.

## Fix it in post - the last option

**Lightroom or Camera Raw.** Use the white balance eyedropper on something genuinely neutral: grey card, white shirt in the same light, a sheet of paper. It sets Kelvin and Tint together and gets you far closer than dragging sliders.

**DaVinci Resolve.** Temp and Tint in the primaries work on log and RAW. For a cast confined to part of the frame - the classic being fluorescent tubes behind a correctly lit subject - use a qualifier or a power window. A global correction fixes the background and pushes the subject magenta.

**What post cannot fix:**

- **A clipped green channel.** Once a channel hits the ceiling the information is gone.
- **Green spill on a greenscreen shoot.** It has already contaminated the matte.
- **Mixed casts across a cut.** If every take drifted differently, you are matching shots one at a time.

## The workflow that stops it recurring

1. Meter the key light for **both** Kelvin and tint before you roll.
2. Correct at the source where you can reach it; in the camera where you cannot.
3. Shoot a grey card at the head of every setup.
4. Check a scope, not your eyes.
5. Lock white balance. Auto WB drifting between takes turns one correction into forty.

Reading tint is the part most people skip, because most meters and every camera preset only give you Kelvin. [KEV]({{ site.appstore_link }}) reports the magenta/green value alongside Kelvin on iPhone and iPad, which is what tells you how much to gel before you start guessing.

[Get KEV on the App Store →]({{ site.appstore_link }})
