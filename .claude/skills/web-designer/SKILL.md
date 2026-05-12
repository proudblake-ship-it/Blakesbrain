# Skill: Website Builder

**Name**: Web Designer
**Description**: Build professional, responsive single-page websites using HTML, CSS, and JavaScript. No frameworks required — clean, self-contained files.

**Trigger phrases**:
- "Build me a website"
- "Create a landing page for..."
- "Design a website for [business]"
- "Update my website"
- "Add a section to my site"

---

## Instructions

### Before Building
1. Read `context/business-info.md` for brand details, services, USP, and target market.
2. Ask the user (if not specified): What is the website for? Who is the audience? What pages/sections do they need? Do they have brand colors, logo, or font preferences?
3. Determine the structure: single page (landing page) or multi-section scroll.

### Build Process
1. Create a single `index.html` file containing all HTML, CSS, and JavaScript inline.
2. Use responsive design — mobile-first, works on all screen sizes.
3. Use Google Fonts via CDN (no local font files needed).
4. Use CSS Grid or Flexbox for layout. No CSS frameworks unless requested.
5. Include smooth scroll behavior for anchor navigation.

### Standard Sections
A typical business website includes (adjust based on the business):

1. **Hero**: Business name, tagline, primary CTA button. Full-width, strong visual impact.
2. **Services**: Grid or card layout of 3-6 services. Icon or visual + short description for each.
3. **About**: Brief trust-building paragraph. Not a company history essay.
4. **Testimonials/Social Proof**: 2-3 customer quotes or review highlights. Star ratings if available.
5. **Contact**: Phone, email, address, service area. Contact form if requested.
6. **Footer**: Business name, copyright, links.

### Design Principles
- Clean whitespace. Do not crowd elements.
- High contrast text (dark on light or light on dark).
- Buttons should look clickable — distinct color, padding, hover state.
- Images: use placeholder boxes with descriptive text if no real images provided.
- Typography: one display font for headings, one clean font for body text.
- Limit color palette to 2-3 colors maximum.

### Copy Rules
- Customer-facing, not sycophantic. No "incredible", "world-class", "passionate team".
- Service descriptions: 1 sentence max.
- About section: brief, trust-building, factual.
- Let the design do the heavy lifting — less text, more impact.

### Technical Standards
- Semantic HTML (header, nav, main, section, footer).
- Alt text on all images.
- Meta viewport tag for mobile.
- Page load: no external dependencies beyond Google Fonts and any icon CDN.
- Test by opening the file directly in a browser.

### Rules
- Save to `outputs/[business-slug]/index.html`.
- Always show the user the file path so they can preview.
- Do not use stock photo URLs that may break — use placeholder divs with background colors instead.
- Present the site for review before considering it final.
