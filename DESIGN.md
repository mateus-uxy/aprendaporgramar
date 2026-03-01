# Design System: CodeForge Academy
**Aesthetics:** Premium Developer Platform

## 1. Visual Theme & Atmosphere
The CodeForge design system projects an ultra-premium, modern, and slightly aggressive "Hacker/Professional" aesthetic. It relies on a high-contrast dark mode approach. The atmosphere feels clean, structured, and focused, utilizing deep blacks, very dark grays, and highly saturated primary/secondary colors (Blue and Orange) that cast vivid neon shadows to guide the user's journey.

## 2. Color Palette & Roles
* **Forge Blue (#2563eb / sky-400):** The primary brand color. Used for main CTA buttons (e.g., "Acessar Forja"), active states, and glowing accents inside the UI. Represents technology, trust, and backend logic.
* **Forge Orange (#f97316 / orange-500):** The secondary brand color. Used for contrast, "Hot/New" elements, warning highlights, and gamified aspects like streaks ("14 DIAS").
* **Background Black (#0c0c0e):** The absolute background color of the application. It's almost pitch black, offering immense contrast to text and panels.
* **Surface Slate (#121216 & #16161a):** Used for elevated cards (like the learning tracks) and navigation bars. They separate sections subtly from the absolute dark background.
* **Borders (#27272a):** Extremely faint, 1px borders used on glass panels and cards.

## 3. Typography Rules
* **Font Family:** "Montserrat" (sans-serif) is used exclusively for a bold, geometric, and modern feel.
* **Headings:** Very bold and often *Italicized* (`font-black`, `italic`, `tracking-tighter`). Titles like "FALA, ADMINISTRADOR!" use negative tracking and uppercase formats for a cinematic, imposing look.
* **Body Text:** Regular weight. Usually colored in `slate-400` or `slate-500` to sit cleanly behind the high-contrast titles.
* **Gradients:** Text gradients are heavily utilized in titles to highlight key concepts (e.g., `linear-gradient` from Blue to Light Blue, or Orange to Orange-Light).

## 4. Component Stylings
* **Cards (Trails/Courses):** Substantial corner roundness (`rounded-[2rem]`). They have a solid fill (`#16161a`), a faint border that brightens on hover, and a slight Y-axis translation (`-translate-y-[2px]`) to simulate elevation when interacted with. Icons inside cards have their own tinted background square with a heavy drop shadow.
* **Buttons:** Sharp, structured rectangles with somewhat rounded corners (`rounded-xl`). They use solid background colors combined with text (`font-black uppercase`) and a matching colored drop shadow (`shadow-[0_0_15px...]`) to simulate inner light/glow.
* **Tags/Badges:** Pill-shaped or small rounded rectangles (`rounded-xl`) with a 1px border. They combine icons and text, utilizing a translucent text color but an intense colored drop shadow for the "glow" effect.

## 5. Layout Principles
* **Structure:** Clean, grid-based layouts. The sidebar is isolated from the main content on desktops. Large paddings (`p-6` to `p-8`) inside cards give breathing room around the intense typography.
* **Glow & Shadows:** Unlike flat designs, CodeForge relies on colored shadows and drop-shadows on practically every interactive element, logo, or highlight, rather than heavy background fills, ensuring the UI remains dark but "illuminated" by its structural colors.
