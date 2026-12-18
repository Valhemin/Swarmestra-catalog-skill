---
name: Tailwind CSS
category: Stack
default: off
description: Tailwind source detection, theme tokens and production CSS checks
source: https://github.com/PatrickJS/awesome-cursorrules @ b044f956 (CC0-1.0)
when: tailwindcss in deps or tailwind.config.*
---
- Identify the installed major version and CSS entry point. Follow existing theme tokens and the project's source discovery mechanism. Check monorepo and external component paths.
- Map variant inputs to complete class names the build can detect. For values known only at runtime use validated CSS custom properties where appropriate.
- Check actual output in the production build for responsive layouts, focus, disabled, reduced motion and supported themes. Reuse existing component conventions.
