# Adding content

This module is a skeleton; here's how to add the first content. Everything starts
from a copy-paste skeleton in [`sod-class-templates`](https://github.com/mod-sod/sod-class-templates).

## A spell

1. **Source the values** from wago.tools (see [pulling-sod-data.md](pulling-sod-data.md))
   — watch the two traps: modern aura/effect *type* enums differ from 3.3.5a, and
   base points are stored value − 1.
2. **Pick a visual/icon** — reuse an existing `SpellVisualID` / `SpellIconID`; you
   can't recolor a beam without custom art.
3. **Declare it** in `tools/sod_spells.py` (`build_spells(idx)`) — start from
   `sod-class-templates/spell/generator_spec.py`. Add the `SpellScript`/`AuraScript` from
   `sod-class-templates/spell/spell_script.cpp` into `src/` and register it in the loader.
4. **Build the patch** from a [`sod-client`](https://github.com/mod-sod/sod-client)
   checkout (client closed):
   `python build_patch.py --server "<ac root>" --client "<wow>"`. That writes the
   consolidated client patch and this module's `sod_hunter_spell_dbc.sql`.
5. Apply the SQL, restart the worldserver, relaunch the client, and verify in-game.

## A rune + unlock

Runes are data in the [`mod-rune-engraving`](https://github.com/mod-sod/mod-rune-engraving)
catalog. Use `sod-class-templates/rune/` — a guarded `rune_template` insert (classmask
**4**, this module's band **7003000–7003999**) plus an item/quest unlock. The
SQL no-ops cleanly when the engine isn't installed.

## A custom item

Use `sod-class-templates/item/` — an `item_template` row plus a `client_items.json` manifest
entry (so the bag icon resolves). `sod-client` consolidates the icon into the
shared patch. Keep the manifest's `class`/`subclass`/`material`/`display` mirrored
with the SQL.
