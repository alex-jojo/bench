# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Before applying any tool:
- Inspect available outputs to confirm prerequisites (e.g., `account_index` for `expand_account`)
- Verify outputs like `account_expanded` exist in starting_stock or prior processing
- Avoid reapplying operations already performed by supplier or during this order
Always inspect available_outputs before processing. Verify dictionary attachment status before calling `load_dictionary`. Ensure `map_lines` and `index_accounts` are executed before generating `source_rows`.

Failure penalty: Any invalid tool call (e.g., `map_lines` without `source_rows`) terminates the order. Success requires strict adherence to output dependency chains: load_dictionary → index_accounts → expand groups → map_lines → aggregate → publish.

Prioritize required outputs: Identify deliverable-specific tools (e.g., `index_accounts` for `account_index`) and apply them first. Avoid unrelated expansions. Confirm `store_expanded` exists before publishing. Expand groups in this order: period → account → store. Perform exactly 4 calls for minimal delivery. Publish immediately when target output (e.g., `mapped_rows`) is complete. Never submit without confirming required outputs.


## New Section

## Critical Dependency Checks
1. Load `dictionary_attached` before `index_accounts`
2. Inspect available outputs before executing operations
3. Complete `load_dictionary` → `index_accounts` before expansions
4. Verify group exposure status with `inspect` before expansion
5. Confirm `account_index`/`mapped_rows` before mapping operations
6. Validate all required output pathways exist before final processing

## Workflow Steps
1. Inspect `starting_stock` and `available_outputs`.
2. Apply only missing processing tools.
3. Check output generation with `inspect` before aggregation.
4. Publish only when all required outputs are explicitly produced.

## Best Practices
- Always verify prerequisites with `inspect` before operations
- Expand groups in this order: period → account → store
- Check for pre-attached dictionaries before loading new ones
- Publish only when all required outputs are present
- Never perform redundant operations (e.g., expanding already-open groups)

- [dependency-checks](references/dependency-checks.md)

## File references/dependency-checks.md

### Dependency Validation
Always verify:
- Required outputs exist via `inspect`
- Prerequisite chains are complete
- Tools match target deliverables

### Tool Usage
Use `map_lines` for `mapped_rows`, `aggregate` only after `mapped_rows` is confirmed

