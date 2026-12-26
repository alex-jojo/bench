---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---
# Workflow dependency skill

## Starting Stock Requirements
- **supplier_batch**: Always present in starting_stock (no action required)
- **source_rows**: Required for map_lines; may be missing (requires expand_period/expand_store)
- **dictionary_attached**: Required for index_accounts, map_lines, and publish (must be generated via load_dictionary)

## Mandatory Prerequisites
### Expansion Dependencies
- **expand_period** is required to generate **source_rows** (R12/R08, R12/R09) if not in starting_stock
- **expand_account** is required for **account_expanded** (R12/R01, R12/R03)
- **expand_store** is required for **store_expanded** (R12/R02, R12/R08)

### Mapping & Aggregation
- **load_dictionary** must be executed before **map_lines** or **index_accounts** (R12/R14, R12/R16, R12/R19)
- **map_lines** requires **source_rows** (R12/R15) and **dictionary_attached** (R12/R16)
- **aggregate** requires **mapped_rows** (R12/R17) and produces **store_totals**

## Rejected Operations
- **expand_store** without **mapped_rows** or exposed store groups (R12/R11)
- **load_dictionary** without **account_index** (R12/R12)
- **expand_period** without **dictionary_attached** or **mapped_rows** (R12/R13, R12/R20)
- **aggregate** without **mapped_rows** (R12/R17)
- **publish** without **period_expanded** (R12/R18) or **dictionary_attached** (R12/R19)

## Terminal Acceptance Conditions
- **publish** succeeds only when:
  - All required outputs (e.g., **mapped_rows**, **store_totals**, **period_expanded**) are present
  - **dictionary_attached** is available (R12/R19)
  - **period_expanded** is available if required (R12/R18)

## Feasible Path Example (deliverable: mapped_rows)
1. **load_dictionary** (produces dictionary_attached)
2. **expand_period** (produces source_rows if not in starting_stock)
3. **map_lines** (produces mapped_rows)
4. **publish** (requires mapped_rows and dictionary_attached)

## Unresolved Branches
- Whether **expand_account** or **expand_store** alone can generate **source_rows** (R12/R09)
- Whether **index_accounts** requires **dictionary_attached** (R12/R14)
- Whether **aggregate** is optional for deliverables not requiring **store_totals** (R12/R06)
