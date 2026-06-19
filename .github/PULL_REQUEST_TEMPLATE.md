## What this adds

<!-- The Hunter spell/rune/item, and the real SoD id(s) it uses. -->

## Checklist

- [ ] Sourced values from wago.tools / Wowhead Classic (not guessed).
- [ ] Spell declared in `tools/sod_spells.py`; SQL regenerated via `sod-client`.
- [ ] Items mirrored in `tools/client_items.json` (class/subclass/material/display).
- [ ] Base SQL is idempotent and scoped to this module's ids.
- [ ] Used this module's ID bands (runes 7003000–7003999) or a real SoD id.
- [ ] Verified in-game: casts, icon/cost/cooldown, effect/proc, sane combat log.
- [ ] No core edits; American English spelling.
