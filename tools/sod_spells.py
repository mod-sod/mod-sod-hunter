#!/usr/bin/env python3
"""mod-sod-hunter spell spec — the declarative source for this module's custom
spells. Consumed by sod-client (build_patch.py) to build the consolidated client
patch and this module's server sod_hunter_spell_dbc.sql.

SKELETON: no spells yet. Add entries to build_spells(idx); see
sod-class-templates/spell/generator_spec.py for one entry and sod-client's docs/architecture.md
for every key. Shared WoW enum constants come from sod_dbc; class-specific ids
(skill lines, custom SpellVisual ids) go here.
"""

from sod_dbc import *  # noqa: F401,F403  (shared WoW enum constants)


def build_spells(idx):
    """Return this module's spell list. `idx` is the runtime resolver
    (icon-name/cast/duration/range -> DBC index/id). Empty until content is added.
    """
    return []


# Custom SpellVisual rows for sod-client to add (clone_from + zeroed fields), e.g.
#   SPELL_VISUALS = [{"id": <new>, "clone_from": <existing>, "zero_fields": [3]}]
SPELL_VISUALS = []

# IDs this module used to ship and now cleans out of its tables (none yet).
RETIRED_IDS = []
