# Translate a visual brief to the project's design source

Start with the approved audience, task and design constraints. Match terms in the brief to actual components. Keep existing names for equivalent tokens. Where a mockup conflicts with an accessibility requirement, flag the conflict and propose a tested alternative.

| From the brief | Record in the design source | Verify |
|---|---|---|
| Palette | Semantic foreground and surface pairs for each supported theme | Readability in each state |
| Type and spacing | Existing scale, fallback fonts, density and wrapping | Long localized strings and zoom |
| Layout | Reading order, breakpoints, collapse and overflow | Narrow and wide renders |
| Components | Default, focus, pending, disabled, empty and error states | Keyboard, cancel and recovery |
| Motion | Transition intent and reduced-motion behavior | Interruption and rapid repeated actions |

For a new decision include its source and affected screens. Prefer a direct link to the canonical token file over copying its contents.
