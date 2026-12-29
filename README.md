# Narrows Linux (working name)

Debian 13 (trixie) + Xfce + Calamares live/install ISO for Manitoba First
Nations schools and band offices. Offline-first: community wallpapers with
matching color themes, kids language and history apps, no accounts, no
tracking. By [Uphill Tech](https://uphilltech.ca) — support@uphilltech.ca.

**Status: prototype v0.1 in build.** The pilot Nation may name its own
edition and owns its branding/language content. Placeholder branding must
never ship as a product. Language content is dictionary-checked only;
placeholder packs are marked — no invented translations.

## Try or install
Boot the ISO from USB: "Try" runs live without installing; the Calamares
installer installs alongside Windows or erases the disk. Minimum 2 GB RAM
(4 GB comfortable), 20 GB disk.

## Themes
`narrows-theme <anishinaabe|cree|oji-cree|dakota|dene|metis|storytelling>`
switches wallpaper + panel + accent colors. Storytelling is the default.

## Educational apps (offline, in the ISO)
Animal Words, Syllabics Explorer, History Quest — single-file HTML/CSS/JS
in Firefox ESR, zero external requests. Updates and new apps ship through
the Narrows APT repository (`narrows-kids-apps`, `narrows-themes`,
`narrows-language-packs`) — no OS reinstall.

## Build
Debian 13 host/VM with live-build: see `PLAN.md`, `auto/config`,
`config/package-lists/`, `scripts/test-qemu.sh`.

## Support / Donate
Narrows Linux is free for Nations, schools and families. Sponsorship pays
for development time, language content with fluent speakers, and testing
hardware. Sponsor via the **Sponsor** button on GitHub, tip on [Ko-fi](https://ko-fi.com/uphilltech), or contact
support@uphilltech.ca. Donations are not tax-deductible.
