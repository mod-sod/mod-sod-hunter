# mod-sod-hunter

An [AzerothCore](https://www.azerothcore.org/) module for custom **Hunter**
spells inspired by *Season of Discovery* (SoD) Classic, targeting WotLK **3.3.5a**.

> **Status: skeleton.** This repo is a ready-to-go starting point with **no
> content yet** — the wiring, contribution templates, and docs are in place so you
> can add the first Hunter spell/rune/item and open a PR. Contributions
> welcome!

It plugs into AzerothCore via the standard module system — no core edits. The
parent server's conventions (build, databases, code style) are authoritative; this
module follows the same pattern as the reference
[`mod-sod-mage`](../mod-sod-mage).

## How it works

- **Spells / items are data.** You declare them in `tools/sod_spells.py` (spell
  spec) and `tools/client_items.json` (item icons); the shared
  [`sod-client`](https://github.com/mod-sod/sod-client) pipeline builds the one
  consolidated client patch. This module ships no build tooling.
- **Runes (optional).** With the
  [`mod-rune-engraving`](../mod-rune-engraving) engine installed, this module's
  spells can be acquired as engravable runes (data-only coupling). This module owns
  the rune-id band **7003000–7003999**.
- **No-op until populated.** `SodHunter.Enable = 1` by default, but the
  module does nothing until content is added.

## Contributing

Start from the copy-paste skeletons in [`sod-class-templates`](https://github.com/mod-sod/sod-class-templates): copy a
file into its real location, fill the `<PLACEHOLDER>` blanks, and open a PR. See
[CONTRIBUTING.md](CONTRIBUTING.md) and [`docs/`](docs/Home.md).

## ID bands

Reuse the **real SoD id** whenever the ability exists in SoD. Otherwise pick from
this module's documented bands:

| Kind | Band |
|---|---|
| Runes (engine catalog) | `7003000–7003999` |
| Server-only helper spells | `900300–900399` |
| Class creatures | `700500–700599` |

Hunter AzerothCore classmask: **4**.

## License

GPL v2 (inherited from AzerothCore). See [LICENSE](LICENSE).
