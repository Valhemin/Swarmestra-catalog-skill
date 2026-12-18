---
name: visual-design-critique
description: Critique screenshot composition, spacing, typography and hierarchy using visible details and concrete adjustments.
---

# Critique a rendered design

Use the supplied image or capture the relevant state through an available browser. Record viewport, task and visible region. For a static image, label inferred measurements and reserve conclusions about behavior, focus order and responsiveness until they can be tested.

### Pass 1 — 5-second impression (squint test)
Look at the screenshot without reading anything.
- Is there a clear focal point?
- Does the eye know where to go first?
- Does it feel heavy/light/balanced?
- First emotional reaction: polished / amateur / cluttered / empty?

### Pass 2 — Hierarchy scan
- Is there one primary action per screen?
- Are heading → subheading → body → label sizes clearly distinct?
- Does anything compete for attention that shouldn't?

### Pass 3 — Spacing and alignment grid
- Do elements align to an invisible grid? (look for ragged left edges, inconsistent gaps)
- Is spacing consistent between similar element types?
- Are there any "floating" elements with no clear group membership?

### Pass 4 — Color and contrast
- Can you read all text without strain?
- Are interactive elements visually distinct from static content?
- Is color used consistently for the same meaning across the screen?

### Pass 5 — States and edge cases
- What does this look like with a long name / long text?
- Is the empty state handled?
- Does it look right at mobile width? (mentally compress to 375px)

---

## Prioritize observable problems

For each affected region identify a visible detail, its impact on the intended task, the smallest concrete adjustment and how to compare the result. Refer to actual token names if available. Give a short priority order. If the user requested implementation, apply scoped fixes and compare the same screen at the same dimensions with the same data.

## Critique dimensions reference

### Typography problems to look for
- Body text > 16px or < 13px
- Line height < 1.4 on body text (lines feel cramped)
- Line length > 80 chars (too wide to read)
- Font weight > 500 on body text (heavy, fatiguing)
- All-caps without `letter-spacing: 0.05em`
- Two competing typefaces that don't harmonize

### Spacing problems to look for
- Non-8-base values (`13px`, `22px`, `7px`) — use 4/8/12/16/24/32/48
- Cards with < 16px padding
- Icon touching adjacent label (gap < 6px)
- Section breaks that feel arbitrary (too much or too little separation)
- Different spacing between same-type elements on the same screen

### Color problems to look for
- Text contrast below 4.5:1 on normal text, 3:1 on large text
- Pure `#000000` or `#ffffff` in UI (too harsh)
- More than 3 accent colors active at once (visual noise)
- Semantic color inconsistency (red used for both error AND a tag)
- Muted text using a random grey instead of `rgba(base, 0.5)`

### Layout problems to look for
- Nothing aligns to a visible grid (ragged edges everywhere)
- Centered layout where left-aligned would be more readable
- Equal-width columns forcing unnatural content distribution
- Important CTA buried below the fold or in a visual dead zone
- No clear visual grouping (proximity) between related items

### Interaction state problems to look for
- Button with no hover state
- Input with no focus ring
- Disabled element that looks the same as enabled
- Loading state not differentiated from loaded state
- Clickable element not obviously clickable (no cursor, no affordance)

### Common "AI-generated UI" tells to eliminate
- Centered hero + 3 equal cards — every AI app looks like this
- Random gradient on every surface
- `border-radius: 9999px` on non-pill elements
- Glassmorphism without purpose
- Shadow on shadow (border + box-shadow + gradient on same element)
- Every section the same visual weight
- Generic placeholder icons (generic chart icon for "analytics", generic person icon for "users")

---

## Example

On the invoice list, the due date and amount share the same low-emphasis style as row metadata. Overdue items are hard to distinguish. Use the existing warning text token and a visible overdue label. Recheck scanning with long account names, zoom and a monochrome view.
