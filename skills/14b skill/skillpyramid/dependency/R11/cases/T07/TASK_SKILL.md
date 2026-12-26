# Reporting-Line Mapping Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Data-mapping task to deliver `mapped_rows` by assigning reporting lines to source accounts, using minimal calls and respecting resource constraints.

## Possible Strategies
1. Confirm `source_rows` availability via `expand_period` if missing
2. Prepare prerequisites: `load_dictionary` → `index_accounts`
3. Execute mapping via `map_lines`
4. Finalize with `publish` when `mapped_rows` is available

## Retrieved Lessons
- **dependency-r11-r06**: Mapping requires dictionary and index preparation (load_dictionary → index_accounts → map_lines)
- **dependency-r11-r20**: Period expansion enables source_rows access (expand_period is required if source_rows is missing)
- **dependency-r11-r07**: Indexing must precede mapping in workflow (index_accounts before map_lines)

## Execution Checklist
1. [Verify] Check if `source_rows` is in available_outputs
   - If missing: Use `expand_period` to unlock `source_rows` (and `period_expanded`)
2. [Prepare] Execute `load_dictionary` to attach account dictionary
3. [Prepare] Execute `index_accounts` to build account index
4. [Map] Execute `map_lines` to assign reporting lines to source accounts
5. [Confirm] Verify `mapped_rows` appears in available_outputs
6. [Finalize] Use `publish` to submit deliverable

## Cautions
- Avoid expanding unnecessary groups (e.g., `expand_store` is already in starting_stock)
- Confirm `account_index` is available before calling `map_lines`
- Respect work unit limits (4 units available; each processing step consumes 1)
- Do not call `aggregate` for this deliverable (target is `mapped_rows`, not `store_totals`)

Current observations and environment feedback always override this skill.