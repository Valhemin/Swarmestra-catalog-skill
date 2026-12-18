---
name: brand-visual
description: Develop a branded campaign image brief and short video script from approved identity, audience, channel and message.
---

# Brand Visual

Read before starting:
- `docs/design/BRAND.md` — colors, fonts, logo, tagline, brand voice
- `docs/design/DESIGN.md` — design tokens
- Use the supplied channel, audience and verified benefit. If a brand document is unavailable, use approved brand assets and identify missing decisions before rendering.

---

## What makes an effective ad image

The image has one job: stop the scroll and make the viewer want to read the message. Most ad images fail because they show the product, not the outcome.

### The outcome-first rule

- ❌ Show: screenshot of the app dashboard
- ✅ Show: the person who used the app — what does their life/work look like now?

- ❌ Show: feature list bullets on a gradient background
- ✅ Show: the before/after — the painful state vs. the resolved state

- ❌ Show: logo + tagline centered on a background
- ✅ Show: the result the buyer wants, with the brand mark secondary

### Image composition requirements

1. **One focal point.** The eye should land on one thing within 2 seconds. If there are two competing focal points, remove one.
2. **Text on image: maximum 7 words.** Any more and it won't be read on mobile. Condense the approved campaign message.
3. **Brand colors from DESIGN.md.** Never introduce a new color not in the token system.
4. **Readable at 200×200px.** Test this — ad thumbnails are often tiny. If the text is illegible at small size, remove it or enlarge it.
5. **No generic stock photo people.** Use brand assets, product output, or abstract representation. Stock photos of smiling people in offices have zero credibility.

### Image prompt structure (for AI image generation)

Write the prompt as:
```
[Subject/outcome being shown], [lighting/mood], [composition type], [color palette from BRAND.md], [style — photorealistic/illustrated/flat], [negative: what to exclude]

Format: [W×H px], [aspect ratio], [platform — Instagram square / Facebook banner / etc.]
```

Example:
```
A Vietnamese freelancer confidently closing a laptop after completing a project, warm natural light, medium shot from slight above, brand colors: #[hex] and #[hex], clean flat illustration style
Negative: generic office, stock photo look, cluttered background
Format: 1080×1080px, 1:1, Instagram feed
```

---

## What makes an effective short video (30–60 seconds max)

The video has one narrative: **before → action → after**. This is not a feature tour.

### Structure (applies to 15s, 30s, and 60s)

| Second | Content |
|---|---|
| 0–3 | The pain (show it, don't explain it) — the viewer must recognize themselves immediately |
| 3–10 | One action (the product solving the problem) — the simplest possible demonstration |
| 10–25 | The outcome (show the after state — what changed) |
| 25–30 | Brand mark + one CTA line |

**Expand for 60s by deepening the "outcome" section — show more proof or a second scenario. Never expand by adding more features.**

### Video requirements

1. **No voiceover that reads the UI labels aloud.** If the video shows clicking "Submit," the voiceover should say the outcome ("Done in 30 seconds") — not "Click Submit."
2. **Sound-off must work.** 85% of social video is watched without sound. Every key message must be readable as on-screen text.
3. **First 3 seconds decide everything.** The opening must show motion, recognition, or conflict — not a logo animation.
4. **One CTA at the end.** Not three options. One: link, message, or join.

### Video script/prompt structure

Write as a shooting script or AI video prompt:

```
Scene 1 (0–3s): [Visual description] — [On-screen text if any] — [No VO / VO line]
Scene 2 (3–10s): [Visual description] — [On-screen text] — [VO line]
Scene 3 (10–25s): [Visual description] — [On-screen text] — [VO line]
Scene 4 (25–30s): [Logo placement] — [Tagline] — [CTA text]

Platform: [channel]
Format: [W×H, aspect ratio]
Duration: [Xs]
```

---

## Deliver and verify

Use the requested channels, languages and file formats. When localization is requested, keep the claim and visual intent consistent, then check each language for line breaks, font coverage and voiceover duration. Verify that scene times sum to the requested runtime. Keep the logo within the safe area.

Deliver the requested brief or script in the existing campaign workspace or in the response. Label produced assets separately and inspect any rendered files. Obtain authorization before paid rendering or external publication.
