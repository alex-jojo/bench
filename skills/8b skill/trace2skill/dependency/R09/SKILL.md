---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Critical Workflow Steps
1. **Verify initial state**: Confirm `base_worksheet` exists with no pre-expanded groups (`account_expanded`, `period_expanded`, `store_expanded`). Ensure `starting_stock` contains required inputs and `dictionary_attached` is present.
2. **Sequential expansion**: Expand groups in order: `expand_store` → `expand_period` → `expand_account` to produce required outputs like `store_expanded`, `period_expanded`, and `account_expanded`.
3. **Load dictionary**: Call `load_dictionary` immediately if `dictionary_attached` is missing to enable mapping.
4. **Map and aggregate**: Use `map_lines` with the dictionary, then `aggregate` mapped rows for delivery.
5. **Validation checkpoints**: Confirm `dictionary_attached`, `account_expanded`, and `mapped_rows` exist before publishing. Monitor work units (≥6 remaining) and ensure no redundant operations.
6. **Publish only when ready**: Submit the worksheet only after validation confirms all dependencies are met and deliverable requirements are satisfied.

### Tool Dependency Validation
- Always load `dictionary_attached` before expansions
- Check `inspect` output availability before critical operations
- Follow tool dependency chains: `index_accounts` → `load_dictionary` → `map_lines` → `aggregate` → `publish`

### Failure Prevention
- **Do not publish** until `dictionary_attached` and all required expansions are present
- **Always inspect** worksheet state with `inspect` before critical operations
- **Follow tool dependencies** strictly: some tools require prior outputs to function

**Warning**: Excess steps or skipped prerequisites void deliverables. Use minimal calls and direct output verification.


## Learning objective

## Critical workflow checklist
- Verify output availability before processing
- Ensure required outputs (e.g., `mapped_rows`, `store_totals`) are explicitly produced
- Track operation prerequisites to prevent candidate_void failures
- Confirm `source_rows` appears in `available_outputs` before publishing
- Use exactly 5 calls: 4 expansions + 1 publish
- Never reapply operations already in `starting_stock`

## New Section

## Critical operation sequence
1. Check initial state for `base_worksheet`, `account_expanded`, `period_expanded`, `store_expanded`, `source_rows`, and `account_index`
2. Execute `dictionary_attached` → `account_expanded` → `map_lines` → `aggregate` → `publish` in order
3. Confirm `mapped_rows` exists before aggregation
4. Publish only when `store_totals` are present and all prerequisites are met
5. Never reapply operations already in `starting_stock`