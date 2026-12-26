# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

[See dependency-checks.md for detailed verification patterns]


## New Section

## Validation Checkpoints
1. Always check `available_outputs` after each operation via `inspect`
2. Ensure worksheet contains exact deliverable outputs before `publish`
3. Reuse completed outputs instead of reprocessing data
4. Confirm single-use processing by verifying outputs are not already present
5. Validate group exposure status before expansion
6. Confirm prerequisite outputs exist before critical operations
7. Reinspect worksheet state after any failed operation

## New Section

## Reference: Workflow Patterns
- **Dependency Checks**: Verify `source_rows`, `dictionary_attached`, and expanded groups before mapping
- **Direct Output Generation**: Minimize steps by applying tools producing target outputs (e.g., `map_lines` → `mapped_rows` → `aggregate`)
- **Pre-Expanded Groups**: Always check for existing expansions (e.g., `account_expanded`) before attempting to open them
- **Expand Order**: Open outermost groups first (store → period → account)
- **Call Efficiency**: Use exactly 5 calls max (expand, index, map, aggregate, publish)
## Critical Workflow
- Always inspect available_outputs with `inspect` before tool calls
- Verify `account_index` exists before `load_dictionary`
- Follow strict sequence: `index_accounts → load_dictionary → expand_account/period/store → map_lines → aggregate`
- Use `publish` only after `dictionary_attached` and `store_totals` are present
- Check worksheet state after every 2 operations to prevent unmet dependencies
- Confirm starting_stock contains `supplier_batch` and required outputs
- Handle failures by reassessing sequence and attempting alternative valid operations

### Key Steps
1. Load dictionary first: Call `load_dictionary` immediately
2. Expand only required groups (store → period → account)
3. Generate direct outputs (`mapped_rows`, `store_totals`) when prerequisites met
4. Use exactly 5 calls max: expand → index → map → aggregate → publish
5. Publish immediately when `mapped_rows` meets delivery requirements

- [Dependency Checks](references/dependency-checks.md)


## File references/dependency-checks.md

# Prerequisite Verification Pattern
1. Before expanding groups, inspect for exposure status
2. Validate all outputs listed in `available_outputs` match expected dependencies
3. Use `inspect` after loading dictionary/index to confirm foundation outputs are ready

### Failure Prevention
- Do not apply operations with missing prerequisites
- Reinspect worksheet state after any failed operation
- Always check group exposure before expansion

