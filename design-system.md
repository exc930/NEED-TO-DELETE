# Nursis — design system

## Themes

- **Dark** is the default: near-black teal background (`#071618`), cards with a soft mint glow.
- **Light** uses a pure white background (`#FFFFFF`), deeper mint cards and darker borders for contrast.
- Users pick **Dark / Light / Match device** in Settings › Appearance.

All values: [`design/tokens/colors.json`](../design/tokens/colors.json).

| Role | Dark | Light |
|---|---|---|
| Background | `#071618` | `#FFFFFF` |
| Primary (icons, active tab, links) | `#4DD4AC` | `#0A6E56` |
| Text | `#EAF6F4` | `#0B2224` |
| Secondary text | `#93B0AE` | `#41585A` |
| Ask / Search cards | gradient `#1C9A7A → #0D5E4B`, white text | gradient `#E3F5EF → #C4E9DC`, dark text |
| Daily Question bulb | gold `#E5C46A` | gold `#9A7110` |

The **Ask** and **Search** cards always share the same colors.

## Type

- Wordmark **"Nursis"**: DM Serif Display, ~40px.
- Everything else: Inter (400–800). Section titles 21px/800, card titles 15–20px/700–800, body 13–15px.

## Logo on Home

"Nursis" with the **caduceus** to its left ([`assets/brand/caduceus.png`](../assets/brand/caduceus.png)), filled in the primary color, with a soft glow in dark mode. No tagline, no heartbeat line.

## App icon

[`assets/brand/app-icon.png`](../assets/brand/app-icon.png) — stethoscope forming a speech bubble around a question mark. **Device icon only; never shown inside the app.** App stores need a full-square version without transparent corners.

## Settings pill

[`assets/brand/settings-pill.svg`](../assets/brand/settings-pill.svg) — the only pill used.

- Flat capsule, **mint `#5EC7A6`** + **coral `#FF6A3D`**, same in both themes, tilted about −35°.
- No bubble or background behind it; soft drop shadow.
- **Still by default. Tapping it spins it one full turn (~0.7s, ease-out), then opens Settings.** With reduced motion on, it opens Settings without spinning.

## Icons

Only the approved set in [`assets/icons`](../assets/icons) is used — simple, rounded line icons. They are single-color masks: tint them per theme and state (active tab = primary, inactive = text color).

| Icon | Used for |
|---|---|
| search | search bar, Explore tab |
| mic | voice search / voice questions |
| filter | search filters |
| chat | Ask card, Ask tab |
| book-open | Search card, Library tab |
| check | "Available now" badge |
| lock | "Coming soon" badge and locked topics |
| lungs | Anatomy & Physiology |
| clipboard | Fundamentals |
| heart-pulse | Med-Surg, Continue Learning |
| pill | Pharmacology |
| brain | Psych / Mental Health |
| bookmark, recent, layers, calendar | Bookmarks, Recent, My Notes, Study Plan |
| bulb | Daily Question |
| home | Home tab |
| arrow-circle | "open" arrow on cards |
| user | Account (Settings) |

No photos or illustrations.

## Components

- **Cards**: 16–18px corners, 1px border, soft glow; inner thin vertical dividers between icon and text.
- **Section dividers**: a line with a centered pill label ("✓ Available now", "🔒 Coming soon").
- **Available topic**: full-width card — icon tile, divider, topic name, arrow.
- **Coming-soon topics**: compact cards (icon on top, name below, small lock in the corner) in one horizontal row that swipes left/right and snaps card by card; three cards show at a time with the next one peeking in.
- **Bottom nav**: 4 tabs (Home, Explore, Ask, Library), rounded top corners, glowing underline on the active tab.
