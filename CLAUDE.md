# CLAUDE.md - AI Assistant Guide for AI-Artisan Portfolio

This document provides essential context for AI assistants working on this codebase.

## Project Overview

**Project:** AI-Artisan - Professional Portfolio Website
**Owner:** Kim Dong-hwan (김동환) - Organizational Culture Manager/HR Professional
**Type:** Single-page portfolio website showcasing professional background, skills, experience, and projects
**Language:** Korean (ko)

## Technology Stack

| Layer | Technology | Version |
|-------|------------|---------|
| Framework | Next.js | 15.5.2 |
| Language | TypeScript | 5.x |
| UI Library | React | 19.1.0 |
| Styling | Tailwind CSS | 4.0 |
| CSS Processing | PostCSS | - |
| Linting | ESLint | 9.x |
| Deployment | Vercel | Static export |

## Repository Structure

```
AI-artisan/
└── my-portfolio/           # Main application directory
    ├── public/             # Static assets (images, resume, etc.)
    ├── src/
    │   ├── app/            # Next.js App Router
    │   │   ├── layout.tsx  # Root layout with metadata
    │   │   ├── page.tsx    # Main portfolio page
    │   │   ├── globals.css # Global styles + CSS variables
    │   │   ├── sitemap.ts  # SEO sitemap generation
    │   │   └── robots.ts   # robots.txt configuration
    │   ├── components/     # React components
    │   │   ├── NavBar.tsx      # Sticky nav with scroll-spy
    │   │   ├── Hero.tsx        # Hero with typing animation
    │   │   ├── About.tsx       # Introduction section
    │   │   ├── Skills.tsx      # Skills with progress bars
    │   │   ├── Experience.tsx  # Work timeline accordion
    │   │   ├── Projects.tsx    # Projects grid with filtering
    │   │   ├── Contact.tsx     # Contact form
    │   │   └── Footer.tsx      # Footer section
    │   └── data/           # JSON data files
    │       ├── projects.json   # Featured projects
    │       ├── experience.json # Work experiences
    │       └── skills.json     # Skill categories
    ├── package.json
    ├── tsconfig.json
    ├── next.config.ts
    ├── postcss.config.mjs
    ├── eslint.config.mjs
    └── README.md           # Detailed specification document
```

## Development Commands

```bash
# Navigate to project directory first
cd my-portfolio

# Development server (port 3000)
npm run dev

# Production build (static export to /out)
npm run build

# Start production server
npm start

# Run ESLint
npm run lint
```

## Key Configuration Details

### next.config.ts
- **output: 'export'** - Static site generation for Vercel deployment
- **trailingSlash: true** - URLs end with `/`
- **images.unoptimized: true** - Required for static export
- **compress: true** - Enable compression
- **experimental.optimizeCss: true** - CSS optimization enabled

### tsconfig.json
- **Strict mode** enabled
- **Path alias:** `@/*` maps to `./src/*`
- **Target:** ES2017

## Architecture Patterns

### Component Architecture
- All components use `'use client'` directive (client-side rendering)
- Components use React hooks (useState, useEffect)
- Interactive features: scroll-spy, form validation, filtering

### Styling Approach
- **Tailwind CSS 4.0** with PostCSS integration
- **CSS Variables** defined in `globals.css` for theming
- **Custom utility classes:** `card-shadow`, `focus-ring`, `animate-fade-in-up`
- **Responsive design:** Mobile-first with `clamp()` for fluid typography
- **Dark mode:** `prefers-color-scheme` detection ready

### Design System Colors
```css
--color-primary: #2563EB;     /* Blue */
--color-secondary: #0EA5E9;   /* Cyan */
--color-success: #22C55E;     /* Green */
/* Light mode */
--color-background: #FFFFFF;
--color-text: #0F172A;
/* Dark mode */
--color-background-dark: #0B1220;
--color-text-dark: #CBD5E1;
```

## Data Structure

### projects.json
```json
{
  "id": "string",
  "title": "string",
  "role": "string",
  "period": "string",
  "summary": "string",
  "highlights": ["string"],
  "stack": ["string"],
  "links": { "demo": "url", "repo": "url" },
  "thumb": "string",
  "tags": ["string"],
  "metrics": { "key": "value" }
}
```

### experience.json
```json
{
  "company": "string",
  "role": "string",
  "period": "string",
  "bullets": ["string"],
  "links": [{ "label": "string", "href": "url" }]
}
```

### skills.json
```json
{
  "category": "string",
  "skills": [
    { "name": "string", "level": 0-100, "experience": "string" }
  ]
}
```

## Important Conventions

### Code Style
- Use TypeScript strict mode
- Follow ESLint rules (next/core-web-vitals, next/typescript)
- Korean comments and content are acceptable
- Use semantic HTML with ARIA attributes

### Accessibility Requirements
- Skip-to-content link in layout
- ARIA labels and roles throughout
- Semantic HTML landmarks (nav, main, footer)
- Focus rings on interactive elements
- Respect `prefers-reduced-motion`
- Minimum touch target: 44x44px

### Performance Guidelines
- Target Lighthouse score: 95+
- LCP target: ≤ 2.5s
- CLS target: ≤ 0.1
- Use lazy loading for images
- Keep bundle size minimal (JS ≤ 180KB, CSS ≤ 80KB compressed)

### SEO Considerations
- Metadata configured in layout.tsx
- sitemap.ts generates XML sitemap
- robots.ts configures crawler access
- Use semantic heading hierarchy

## Common Tasks

### Adding a New Project
1. Edit `/src/data/projects.json`
2. Add project object with all required fields
3. Place thumbnail image in `/public/images/projects/`

### Adding a New Experience
1. Edit `/src/data/experience.json`
2. Add experience object with company, role, period, bullets

### Adding a New Skill
1. Edit `/src/data/skills.json`
2. Add skill to appropriate category with name, level (0-100), experience

### Modifying Styles
1. Global styles: Edit `/src/app/globals.css`
2. Component styles: Use Tailwind classes inline
3. Theme colors: Modify CSS variables in globals.css

### Adding a New Section
1. Create component in `/src/components/`
2. Use `'use client'` directive if interactive
3. Import and add to `/src/app/page.tsx`
4. Add navigation link in `NavBar.tsx`
5. Update scroll-spy section IDs

## Git Workflow

- **Main development branch:** Check current branch with `git branch`
- **Commit message language:** Korean or English acceptable
- **Commit format example:** `fix: Vercel 배포 오류 해결`

## Deployment

- **Platform:** Vercel (static hosting)
- **Build output:** `/out` directory (static export)
- **Auto-deploy:** Triggered on push to main branch
- **Preview deployments:** Available for PRs

## Troubleshooting

### Build Errors
- Ensure `output: 'export'` is set in next.config.ts
- Check that `images.unoptimized: true` for static export
- Verify all imports are correctly resolved

### Styling Issues
- Check Tailwind CSS 4.0 syntax (some classes differ from v3)
- Verify PostCSS configuration in postcss.config.mjs
- Check CSS variable definitions in globals.css

### TypeScript Errors
- Run `npm run lint` to identify issues
- Check path alias configuration in tsconfig.json
- Verify strict mode compliance

## File Locations Quick Reference

| Need to... | File Location |
|------------|---------------|
| Update metadata | `/src/app/layout.tsx` |
| Modify main page structure | `/src/app/page.tsx` |
| Change global styles | `/src/app/globals.css` |
| Edit navigation | `/src/components/NavBar.tsx` |
| Update projects | `/src/data/projects.json` |
| Update experience | `/src/data/experience.json` |
| Update skills | `/src/data/skills.json` |
| Configure build | `/next.config.ts` |
| Configure TypeScript | `/tsconfig.json` |
| Configure linting | `/eslint.config.mjs` |

## Notes for AI Assistants

1. **Always work from `/home/user/AI-artisan/my-portfolio/`** - The main application code is in this subdirectory

2. **Static Export Mode** - This is NOT a server-rendered app; it exports static HTML. No API routes are functional in production.

3. **Korean Content** - All user-facing text is in Korean. Maintain Korean language for content updates.

4. **Client Components** - All components use `'use client'` due to interactivity requirements.

5. **Tailwind CSS v4** - Note that Tailwind v4 has different configuration from v3. Check `@tailwindcss/postcss` usage.

6. **No .env files needed** - Currently no environment variables are required for basic functionality.

7. **Refer to README.md** - Contains detailed specification document with design guidelines, feature requirements, and quality standards.
