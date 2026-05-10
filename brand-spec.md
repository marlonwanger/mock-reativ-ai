# Reativ-AI Brand Spec

## Color Tokens (OKLch)
| Token | Light Mode | Dark Mode |
|-------|------------|-----------|
| `--bg` | oklch(1 0 0) | oklch(0.129 0.042 264.695) |
| `--surface` | oklch(0.968 0.007 247.896) | oklch(0.279 0.041 260.031) |
| `--fg` | oklch(0.129 0.042 264.695) | oklch(0.984 0.003 247.858) |
| `--muted` | oklch(0.929 0.013 255.508) | oklch(0.485 0.041 260.031) |
| `--border` | oklch(0.929 0.013 255.508) | oklch(0.485 0.041 260.031) |
| `--accent` | oklch(0.208 0.042 265.755) | oklch(0.704 0.04 256.788) |
| `--accent-ring` | oklch(0.704 0.04 256.788) | oklch(0.704 0.04 256.788) |
| `--destructive` | oklch(0.577 0.245 27.325) | oklch(0.577 0.245 27.325) |

## Font Stacks
- **Display/UI**: Inter, Geist, -apple-system, BlinkMacSystemFont, system-ui, sans-serif
- **Body**: Inter, Geist, -apple-system, BlinkMacSystemFont, system-ui, sans-serif
- **Mono**: JetBrains Mono, ui-monospace, Menlo, monospace

## Typography Hierarchy
| Level | Size | Weight | Line Height |
|-------|------|--------|-------------|
| Display | 32px | 600 | 1.2 |
| H1 | 24px | 600 | 1.3 |
| H2 | 18px | 600 | 1.4 |
| Body | 14px | 400 | 1.5 |
| Small | 12px | 400 | 1.5 |
| Micro | 11px | 500 | 1.5 (uppercase, 0.05em tracking) |

## Spacing & Radius
- **Base Radius**: 0.625rem (10px)
- **Scale**: sm:6px, md:8px, lg:10px, xl:14px, 2xl:20px, 4xl:32px
- **Layout**: Sidebar 240px (collapsible), content 24px padding, fluid width

## AI Visual Language
- Gradient: accent → violet → light accent
- Indicator: Sparkle icon (✨)
- Effects: Subtle shimmer on hover for AI fields
- Badges: Small "AI" badge with accent glow

## Layout Posture
1. Clean sans-serif UI, Inter/Geist stack
2. 10px base radius, hairline borders
3. Responsive, supports dark mode via CSS variables
4. WCAG AA contrast compliance, 2px accent focus rings
