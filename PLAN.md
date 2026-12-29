# Narrows Linux — Prototype ISO Plan

Prepared 2026-12-28 for Leandro Oliveira / Uphill Tech.
Working codename only. **The pilot Nation names it, owns the art, and approves the language content.** No generic pan-Indigenous branding.

## 1. Goal of the prototype

Prove, on one bootable USB, that a Nation can run its band office / school
desktops on an OS it controls:

- Installs **fully offline** in under 20 minutes
- Runs well on **old hardware** (target: 2 GB RAM, 15 GB disk, 2012+ laptop)
- Types and displays **syllabics** (Cree / Ojibwe / Oji-Cree / Inuktitut) out of the box
- **No telemetry**, no forced accounts, no licence fees
- Updates from a **local server in the community** when bandwidth is poor
- Looks like *theirs* — name, wallpaper, language first-run choice

Prototype success = a demo Leandro can boot on a real laptop in front of a
Chief/Council, IT lead, or school principal, then install live.

## 2. Stack decision (checked 2026-12-28)

| Layer | Choice | Why |
|---|---|---|
| Base | **Debian 13 "trixie"** stable | Long support, huge archive, `non-free-firmware` solves Wi-Fi on old laptops, Cannux/Maple precedent |
| Build tool | **live-build** (`lb config` / `lb build`) | Debian's own live-image tool; config is plain text in git, reproducible |
| Desktop | **Xfce** (LightDM) | Lightest full desktop; sensible on ≤4 GB RAM. Cinnamon is the fallback if pilot users want a Windows-like feel |
| Installer | **Calamares** + `calamares-settings-debian` | De facto independent installer (KDE neon, Manjaro…); copies live squashfs to disk, works offline |
| Browser / Office | Firefox ESR, LibreOffice, Thunderbird | .docx/.xlsx compatibility for ISC reporting; no account required |
| Fonts/input | Noto (incl. Canadian Aboriginal), `ibus-m17n`, Canadian keyboard layouts | Syllabics render + type without extra installs |
| Updates | `unattended-upgrades` (security only) + **apt-cacher-ng** on a local box | One download serves the whole office/school; cache-only, no full mirror needed |
| Safety net | Timeshift snapshots, UFW on by default | One-click rollback after a bad update |

**Build host note:** live-build must run on Debian (Ubuntu ships an older,
different variant). This workspace host is Ubuntu 24.04 — so build inside a
Debian 13 VM or a privileged Debian container. Disk is fine (137 GB free);
a build needs ~15–25 GB scratch and produces a ~2.5–3.5 GB ISO.

## 3. What's in the ISO (v0.1)

Package lists live in `config/package-lists/`:

- `desktop.list.chroot` — Xfce, LightDM, Calamares, firmware, microcode
- `apps.list.chroot` — Firefox ESR, LibreOffice, Thunderbird, VLC, GIMP, CUPS printing, Syncthing, Nextcloud client, Flatpak
- `language.list.chroot` — locales (en_CA, fr_CA), Noto fonts, IBus/m17n, spellcheckers
- `admin.list.chroot` — unattended-upgrades, UFW, Timeshift, OpenSSH server (off by default), htop, rsync

First-run experience (the part that sells it):

1. Language chooser: English / Français / [Pilot Nation language — placeholder in v0.1]
2. Keyboard chooser with a **live syllabics test box** ("type here: ᑕᐧᐏᐧᐣ")
3. Offline content folder: language resources, community documents (supplied by the Nation)
4. Desktop wallpaper + name = placeholder grey, clearly marked "YOUR NATION'S NAME HERE"

Deliberately **not** in v0.1: AI assistant, custom app store, Nation OS-style
government modules, ARM/Raspberry Pi image, full UI translation (menus stay
English/French until speakers translate — keyboard + fonts + content first).

## 4. Build steps

```sh
# On a Debian 13 build host/VM:
sudo apt install live-build qemu-system-x86 ovmf
git clone <this repo> && cd first-nation-linux-prototype
lb config        # runs auto/config
sudo lb build    # ~20-40 min first time; ISO lands in ./
./scripts/test-qemu.sh live-image-amd64.hybrid.iso
```

Scaffold in this folder is **untested** — first build is step 1 of week 1,
and package names get verified against trixie then.

## 5. Timeline (part-time, ~6–8 hrs/week)

| Week | Deliverable | Exit test |
|---|---|---|
| 1 | Debian build VM, first ISO boots in QEMU (UEFI + BIOS) | Screenshot of Xfce desktop from ISO |
| 2 | Calamares offline install in VM; syllabics typing test; firmware check on a real old laptop | Install with network cable unplugged; type ᐊᓂᔑᓈᐯᒧᐎᓐ in LibreOffice |
| 3 | First-run language/keyboard chooser, placeholder branding, apt-cacher-ng update test, Timeshift rollback test | Second machine updates from local cache only |
| 4 | Pilot USB (×3), 1-page demo script, install on 1–2 real machines | Timed install < 20 min; user opens .docx, prints, browses |

Total prototype effort: **~25–35 hours**. Software cost: **$0**.
Hardware: 3× 16 GB USB sticks + one sacrificial test laptop.

## 6. Test matrix (every release)

- [ ] QEMU UEFI boot + install; QEMU BIOS boot + install
- [ ] 2 GB RAM / 2 vCPU VM still usable
- [ ] Offline install (no network) completes; first login works
- [ ] Syllabics render in Firefox, LibreOffice, file manager (no tofu boxes)
- [ ] Syllabics keyboard input in LibreOffice + browser
- [ ] Wi-Fi on Intel + Realtek laptop; printer via CUPS
- [ ] .docx/.xlsx open, edit, save, reopen
- [ ] Security update via local apt-cacher-ng; Timeshift restore
- [ ] ISO SHA256 published with release notes

## 7. Risks & honest limits

- **Maintenance is the product.** Debian security updates run ~5 years per
  release; someone must rebuild/test ISOs quarterly and answer support calls.
  Price that as a service contract, not a one-time sale.
- **App compatibility:** some ISC/federal portals and accounting packages are
  Windows-only. Mitigation: browser-first check with the pilot office before
  promising a full switch; dual-boot or one retained Windows machine.
- **Translation:** full desktop translation needs fluent speakers paid for
  their work. v0.1 does keyboard/fonts/content; menu translation is phase 2
  with the Nation's language program.
- **Trust/governance:** name, art, language content, and data rules belong to
  the Nation (OCAP). Uphill Tech is the builder/support, not the owner.
- **Secure Boot:** Debian shim handles most machines; test on pilot hardware.

## 8. Decisions Leandro needs to make

1. **Pilot target:** which Nation / school / band office gets the first demo?
   (Manitoba languages to prioritize follow from this: Cree, Ojibwe,
   Oji-Cree, Dakota, Dene.)
2. **Desktop feel:** Xfce (fast, plain) vs Cinnamon (Windows-like, heavier)?
3. **Demo hardware:** do we have an old laptop to sacrifice for testing?
4. **Positioning:** Uphill Tech product, or built with/through ID Fusion
   connections? (Affects who fronts the pitch — not the tech.)

## 9. After the prototype (phase 2, only with a pilot partner)

- Nation-named edition + art; language pack with paid speaker-translators
- Local server bundle: apt cache + Nextcloud + Kolibri/Kiwix offline education
- Fleet management: remote updates, asset inventory, help-desk SLA pricing
- Funding scan: federal/provincial Indigenous connectivity & digital capacity programs

## Name decided 2026-12-28: Narrows Linux
Leandro chose option 1. The Narrows of Lake Manitoba — origin of the name Manitoba (manito-wapow, strait of the spirit) — shared geography across Manitoba's 63 First Nations and 5 language groups. Working name for the prototype; a pilot Nation may still name its own edition.
