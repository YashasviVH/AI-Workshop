---
name: Alexandria
colors:
  surface: '#faf9fa'
  surface-dim: '#dbdadb'
  surface-bright: '#faf9fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f3f4'
  surface-container: '#efedee'
  surface-container-high: '#e9e8e9'
  surface-container-highest: '#e3e2e3'
  on-surface: '#1b1c1d'
  on-surface-variant: '#434653'
  inverse-surface: '#303031'
  inverse-on-surface: '#f2f0f1'
  outline: '#737784'
  outline-variant: '#c3c6d5'
  surface-tint: '#2259bf'
  primary: '#094cb2'
  on-primary: '#ffffff'
  primary-container: '#3366cc'
  on-primary-container: '#e7ebff'
  inverse-primary: '#b1c5ff'
  secondary: '#5a5f63'
  on-secondary: '#ffffff'
  secondary-container: '#dfe3e8'
  on-secondary-container: '#606569'
  tertiary: '#6d5e00'
  on-tertiary: '#ffffff'
  tertiary-container: '#bfab49'
  on-tertiary-container: '#4a3f00'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d9e2ff'
  primary-fixed-dim: '#b1c5ff'
  on-primary-fixed: '#001946'
  on-primary-fixed-variant: '#00419d'
  secondary-fixed: '#dfe3e8'
  secondary-fixed-dim: '#c2c7cc'
  on-secondary-fixed: '#171c20'
  on-secondary-fixed-variant: '#42474b'
  tertiary-fixed: '#f9e37a'
  tertiary-fixed-dim: '#dcc661'
  on-tertiary-fixed: '#211b00'
  on-tertiary-fixed-variant: '#524600'
  background: '#faf9fa'
  on-background: '#1b1c1d'
  surface-variant: '#e3e2e3'
typography:
  headline-lg:
    fontFamily: Noto Serif
    fontSize: 40px
    fontWeight: '700'
    lineHeight: '1.2'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-sm:
    fontFamily: Public Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.4'
    letterSpacing: 0.05em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  gutter: 24px
  margin: 32px
  container-padding: 16px
---

# Alexandria — High-End Editorial

## North Star: "The Digital Curator"
A scholarly, premium reading experience. Dense information made effortless through serif authority and generous whitespace. Now optimized for maximum clarity and intellectual focus in a sophisticated light-mode environment.

## Colors
- **Primary (`#3366cc`):** Links, primary actions, and focus states. Provides a classic academic blue accent.
- **Surface tiers** create hierarchy—no explicit borders. Use background shifts between `surface-container-low` → `surface` to define depth in the clean UI.
- **Tertiary (`#fee77e`):** Archival gold for highlights, curated badges, and high-importance metadata.
- **No-Line Rule:** Never use 1px borders. Define boundaries through background color shifts or the "Ghost Border" technique.
- Use glassmorphism for floating menus (80% opacity + 20px backdrop-blur). Gradient CTAs from `primary` → `primary_container`.

## Typography
- **Headlines:** Noto Serif — large, authoritative, generous leading. Ensures maximum readability and presence on clean, light backgrounds.
- **Body:** Inter — modern clarity for dense text; high legibility for long-form reading.
- **Labels:** Public Sans — archival metadata feel; often used in all-caps or with increased letter spacing for utility.

## Elevation
- Depth through tonal layering, not heavy shadows. Stack surface tokens for natural elevation; higher elements should be slightly brighter or possess very soft shadows.
- Modals: extra-diffused shadows (24-40px blur, 4-6% opacity, tinted `on_surface`) to create a subtle "lifted" feel.
- If borders needed: "Ghost Border" — `outline_variant` at 15% opacity.

## Components
- **Buttons:** Primary = gradient fill, Secondary = surface-container bg + primary text, Tertiary = text + hover underline.
- **Cards:** No divider lines. Use spacing or alternating surface colors to distinguish between content blocks.
- **Inputs:** Clean surface bg, ghost border, focus = primary border.

## Rules
- Use whitespace as structure. Serif for narrative text. One primary action per view.
- Never use sharp corners — minimum `sm` roundness (4px) to maintain a soft, modern editorial feel.
- Light mode is the primary experience; ensure contrast ratios meet AA standards for all gold (`tertiary`) and blue (`primary`) accents against white and off-white surfaces.