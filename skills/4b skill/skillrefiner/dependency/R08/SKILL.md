---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Rules
- **load_dictionary** must be applied to generate **dictionary_attached** (required for publication). If missing, candidate void.
- **expand_store** is required to produce **store_expanded** (target deliverable). If missing, candidate void.
- **map_lines** requires **source_rows** in available_outputs; if missing, candidate void.
- **aggregate** is required to produce **store_totals** (target deliverable). If missing, candidate void.
- **index_accounts** is skipped if **account_index** is already in starting_stock.
- **expand_period** and **expand_account** are optional unless needed for target deliverables.

## Accepted Outputs
- **dictionary_attached** (from load_dictionary)
- **store_expanded** (from expand_store)
- **mapped_rows** (from map_lines)
- **store_totals** (from aggregate)

## Terminal Acceptance
Publish only when all required outputs are present in available_outputs and no irreversible failures occurred.

## Key Observations
- Trace R08/R12: **load_dictionary** failure voids candidate due to missing **dictionary_attached**.
- Trace R08/R13: **expand_store** failure voids candidate due to missing **store_expanded**.
- Trace R08/R15: **map_lines** failure voids candidate due to missing **source_rows**.
- Trace R08/R16: **aggregate** incompatible with **mapped_rows** target.
- Trace R08/R19: **dictionary_attached** missing voids candidate regardless of other steps.

## Conflicts Resolved
- **expand_store** is mandatory for **store_expanded** (R08/R03 vs R08/R13).
- **load_dictionary** is mandatory for **dictionary_attached** (R08/R04 vs R08/R12).
- **map_lines** requires **source_rows** (R08/R15 vs R08/R05).
