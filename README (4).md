# Nursis

A nursing study app: everything for nursing school in one place, organized by topic, searchable all at once, and able to answer questions — using **only the material you load into it**.

Topics start with **Anatomy & Physiology (A&P)**. Fundamentals, Med-Surg, Pharmacology and Psych / Mental Health follow.

## What the app does

| Feature | What it does |
|---|---|
| **Ask** | Type (or say) a question and get a written answer built only from your books and notes. Follow-ups keep the conversation going ("what comes next?"), answers can go short, step-by-step or in depth, and every answer links to the passage it came from. If your material doesn't cover something, it says so instead of guessing. |
| **Search** | Google-style results across every topic. Each result shows the source (textbook chapter and page, or system PDF and heading), a breadcrumb, and a snippet with your words highlighted. Tapping a result opens that exact passage, highlighted. |
| **Library / Reading view** | Read the material itself, with "Ask about this passage" and bookmarks. |
| **Topics** | Browse by subject. Topics with material show as **Available now**; the rest show **Coming soon**. |
| **Settings** | Opened from the spinning pill on Home: Study Preferences, Appearance (Dark / Light / Match device, text size), Notifications, AI & Search, Downloads & Storage, Privacy, Help, About. |

Full detail: [docs/product-spec.md](docs/product-spec.md)

## Design

- Dark mode is the default; light mode uses a white background.
- Hospital/mint green as the main color, the Nursis wordmark with a caduceus, a mint-and-coral pill for Settings.
- Only the approved icon set is used in the app ([assets/icons](assets/icons)).

Full detail: [docs/design-system.md](docs/design-system.md) · tokens: [design/tokens/colors.json](design/tokens/colors.json)

The interactive mockup lives in Claude as a design canvas; a copy of its source files is in [design/mockup](design/mockup) for reference (pictures inside them load only inside that canvas).

## Repository layout

```
docs/            product spec and design system
design/tokens/   color tokens for dark and light mode
design/mockup/   source of the design canvas screens
assets/icons/    approved icons (single-color masks, recolor in code)
assets/brand/    caduceus mark, app icon, settings pill
content/         where study material goes — see content/README.md
```

## Status

Design phase. Next: load the A&P PDFs and build the content index (topics, sections, page numbers) that Search and Ask run on.
