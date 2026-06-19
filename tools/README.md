# mod-sod-hunter tools

This module contributes **data only** to the client patch — no build tooling lives
here. The shared [`sod-client`](https://github.com/mod-sod/sod-client) pipeline
consumes these files and produces the one consolidated client patch (and this
module's server SQL).

## What's here

- **`sod_spells.py`** — the spell spec (`build_spells(idx)`). Empty in the skeleton;
  add your spells here (start from `sod-class-templates/spell/generator_spec.py`).
- **`client_items.json`** — this module's custom `Item.dbc` rows (bag icons). Empty
  (`[]`) until you add an item.

## Building

The patch is built from a `sod-client` checkout, not from here:

```bash
python build_patch.py --server "<azerothcore root>" --client "<WoW client root>"
```

Requires Python 3 + `pympq`, with the WoW client closed. The
[SoD installer](https://github.com/mod-sod/sod-installer) runs it for you.
