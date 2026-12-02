# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Critical dependency sequence: inspect → load_dictionary → index_accounts → map_lines → expand groups → aggregate. Prioritize `mapped_rows` and `store_totals` deliverables. Publish only when worksheet matches requested deliverables.


## New Section

## Critical Workflow Guidelines
### Key Steps
1. **Inspect First**: Verify `available_outputs`, prerequisites, and starting_stock before expansions or irreversible operations.
2. **Load Dictionary Immediately**: Call `load_dictionary` before mapping to ensure `dictionary_attached` is available.
3. **Process in Data Flow Order**: Follow `index_accounts` → `load_dictionary` → `map_lines` → expand groups → `aggregate`.
4. **Expand Strategically**: Open outermost groups (period, account, store) first; expand only what's required for deliverables.
5. **Map Directly**: Achieve `mapped_rows` in one step after data preparation; avoid unnecessary expansions.
6. **Validate Before Publishing**: Use `inspect` to confirm all required outputs (e.g., `source_rows`, `store_totals`) are complete.

### Common Pitfalls
- ❌ Skip dictionary loading or load it late
- ❌ Process out of data flow order (e.g., expand before mapping)
- ❌ Perform redundant expansions or apply operations to existing outputs
- ❌ Publish without verifying `source_rows` in `available_outputs`

- [workflow-patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

## Group Expansion Patterns
1. Expand period → account → store to unlock nested data structures.
2. Validate `account_index` and expanded groups before aggregation.

## Prerequisite Checks
- Ensure `account_index` exists before `map_lines`
- Confirm `dictionary_attached` before line mapping

