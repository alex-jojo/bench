# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


- **Verify prerequisites**: Always inspect `available_outputs` after each step. Confirm required outputs like `store_expanded`/`account_expanded` exist before nested expansions.
- **Follow expansion order**: Expand outermost groups (store/account) first. Period expansion requires these as nested groups depend on their context.

### Critical Dependency Sequence
1. Load dictionary (`load_dictionary`) before expanding any group.
2. Verify `dictionary_attached` via `inspect` before `expand_store`/`expand_account`.
3. After each operation, use `inspect` to confirm outputs are available.

### Key Checks
- Verify output availability before tools like `index_accounts`.
- Complete all deliverables (`mapped_rows`, etc.) before `publish`.

### Critical Workflow Steps
1. Verify prerequisites (e.g., `source_rows`) before `map_lines`.
2. Prioritize group expansions (`expand_store`, `expand_period`) before aggregation.
3. Process in this sequence: load dictionary → expand groups → map lines → aggregate.


Before mapping lines, **load the account dictionary** using `load_dictionary` to ensure required data is attached. Always inspect available outputs with `inspect` before critical operations like mapping or aggregation. Complete the full processing chain: mapping → aggregation → publication to generate required `store_totals` deliverables.

Always execute `map_lines` first to produce `mapped_rows` before any aggregation. Verify output requirements explicitly: `mapped_rows` is mandatory, `store_totals` only if grouping keys are needed. Never apply tools without prerequisite relationships to the deliverable.

Check if `aggregate` is required by inspecting the target deliverable's grouping needs. If no grouping is needed, avoid aggregation until explicit grouping keys are established through prior operations.

Confirm all required outputs (e.g., store_expanded) are present in available_outputs before publication. Follow the exact processing path for deliverables, including loading dictionaries before expansions.

**Critical Workflow**: 
1. Always inspect available_outputs after each tool use to confirm required deliverables (e.g., source_rows) are present
2. Prioritize steps that generate exactly the outputs needed for the deliverable
3. Avoid processing steps that create intermediate outputs (like mapped_rows) when source_rows is required
4. Never publish until the worksheet contains the exact target deliverable


1. Inspect worksheet state first to confirm starting_stock and available outputs
2. Prioritize required outputs (e.g., `dictionary_attached`, `store_expanded`) directly
3. Expand only explicitly needed groups (e.g., store) to unlock critical source rows
4. Validate output completeness before submission using `inspect`



## New Section

## Expand Groups to Unlock Data Sources
Always expand store, period, and account groups to access locked source_rows before applying index_accounts or map_lines.

## Apply Tools Directly After Prerequisites
Use index_accounts immediately after store_expanded, and map_lines immediately after account_index is complete.

## Publish Immediately Upon Completion
Submit the worksheet as soon as the requested deliverable (store_totals) is available through aggregation.
## Critical Workflow Steps
1. **Expand data layers**: Use `expand_period` and `expand_store` first to reveal hidden `source_rows`.
2. **Attach dictionary**: Load `dictionary_attached` before mapping to enable accurate account linkage.
3. **Verify prerequisites**: Confirm `source_rows` and `dictionary_attached` exist before using `map_lines`.
4. **Inspect outputs**: Use `inspect` to validate available outputs before processing.

## Key Workflow Patterns
- Expand outermost groups (store, period, account) sequentially to unlock nested data
- Apply tools directly after prerequisites: `store_expanded` → `index_accounts` → `map_lines`
- Publish immediately upon completion: Use `publish` right after creating `mapped_rows` or `store_totals`
- Validate deliverables: Ensure `available_outputs` contains the requested deliverable (e.g., `store_totals`) before publishing

## Key Workflow Patterns
- **Load dictionary early** with `load_dictionary` for mapping linkage
- **Expand necessary groups** immediately after prerequisites are met
- **Publish immediately** upon achieving deliverable to avoid redundant steps

For detailed examples, see [references/workflow-patterns.md](#workflow-patterns)


## New Section

## Critical Workflow Checks
- **Prerequisite Validation**: Confirm `dictionary_attached` exists before `map_lines`
- **Chain Completion**: After `map_lines`, execute `aggregate` to produce `store_totals`
- **Inspection Step**: Use `inspect` to verify outputs before irreversible operations
1. Always inspect starting_stock and target deliverable requirements
2. Validate available_outputs after each tool call
3. Never publish without required outputs like dictionary_attached
4. Follow the exact processing sequence for deliverables
5. Refer to [workflow-patterns.md](references/workflow-patterns.md) for common patterns

## File references/workflow-patterns.md

## Data Layer Expansion
Always expand outermost groups (`expand_period`, `expand_store`) first to access foundational `source_rows`.

### Dictionary Attachment
Load `dictionary_attached` before mapping to enable accurate account-to-line matching.

### Prerequisite Validation
Check for `source_rows` and `dictionary_attached` existence using `inspect` before executing `map_lines`.

