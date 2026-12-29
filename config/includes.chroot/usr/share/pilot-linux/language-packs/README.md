# Language packs (prototype)

Structure per language: `first-run.json` (welcome/chooser strings),
plus notes on keyboard/font support. UI menus remain English/French in
v0.1; Indigenous-language UI translation is phase 2, done with paid
fluent speakers from the pilot Nation — never machine-invented.

| Code | Language | v0.1 status |
|---|---|---|
| en_CA | English (Canada) | first-run strings done |
| fr_CA | Français (Canada) | first-run strings done |
| crk | Plains Cree (ᓀᐦᐃᔭᐍᐏᐣ) | syllabics font + keyboard test; strings await speakers |
| oj | Ojibwe / Anishinaabemowin | font + keyboard test; strings await speakers |
| ike | Inuktitut (ᐃᓄᒃᑎᑐᑦ) | IBus/m17n input; strings await speakers |

Packages (config/package-lists/language.list.chroot): locales,
keyboard-configuration, fonts-noto-core/extra (Canadian Aboriginal
syllabics), ibus + ibus-m17n, hunspell en-CA/fr.

Syllabics render test string (must not show tofu boxes):
ᐊᓂᔑᓈᐯᒧᐎᓐ  ᓀᐦᐃᔭᐍᐏᐣ  ᐃᓄᒃᑎᑐᑦ
