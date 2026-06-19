# Contributing to mod-sod-hunter

This module is a **skeleton** — adding the first content is exactly what it's for.

**Start in [`sod-class-templates`](https://github.com/mod-sod/sod-class-templates).** Each folder is a copy-paste
starting point for one kind of content (a spell, a rune + unlock, an item). Copy
the file into its real location, fill the `<PLACEHOLDER>` blanks, and open a PR.
The templates are reference only — you copy what you need into your module.

**The full recipes** live in [`docs/`](docs/Home.md) and, for the shared client
patch and the spell-spec format, in
[`sod-client`](https://github.com/mod-sod/sod-client).

**Conventions**

- No core edits — everything stays under `modules/mod-sod-hunter/`.
- Prefix C++ classes and SQL with `sod_hunter_` / `SOD_HUNTER_` so custom
  content is greppable.
- Hunter classmask is **4**; this module owns rune-id band
  **7003000–7003999**.
- Source accurate SoD values from wago.tools / Wowhead Classic — never guess
  (see [docs/pulling-sod-data.md](docs/pulling-sod-data.md)).
