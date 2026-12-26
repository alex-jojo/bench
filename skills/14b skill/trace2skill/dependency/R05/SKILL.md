---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Prerequisite Verification and Inspection
1. **Inspect First**: Always use the `inspect` tool to confirm available outputs and worksheet state before applying expansions or processing tools.
2. **Dependency Order**: Account and store expansions must precede period expansion. Expansion operations open only the outermost remaining group, requiring earlier groups to be resolved first.
3. **Critical Prerequisites**: Confirm `account_index` exists before calling `load_dictionary`. Verify `source_rows` is available before applying `map_lines`. Aggregation operations require `mapped_rows` as input.


## Output Reuse and Efficiency
1. **Check Available Outputs**: Before applying tools, inspect for existing `mapped_rows`, `store_totals`, or other outputs to avoid redundant processing.
2. **Skip Unneeded Steps**: Use inspection results to bypass expansions or operations that have already been completed.
3. **Targeted Processing**: Focus on deliverable requirements: source_rows → map_lines + group expansions; store_totals → aggregate.


## Workflow Dependency Chain
1. **Expansion Sequence**: `expand_store` → `source_rows` → `map_lines` → `aggregate`. Never apply `map_lines` without confirmed `source_rows`.
2. **Validation After Each Step**: Inspect worksheet state immediately after expansions or operations to verify prerequisites are met.
3. **Failure Prevention Checklist**:
   - [ ] Before `map_lines`: Confirm `source_rows` in available_outputs
   - [ ] Before `aggregate`: Ensure `mapped_rows` exists
   - [ ] After expansions: Validate worksheet state via `inspect`
   - [ ] If data missing: Trace back to required expansion operations


## Critical Workflow Sequence
1. **Attach dictionaries first**: Always execute `load_dictionary` before any mapping operations.
2. **Verify prerequisites**: Use `inspect` after attaching the dictionary to confirm `dictionary_attached` is present.
3. **Order-dependent steps**: Follow this sequence: `load_dictionary` → `index_accounts` → `expand_store` → `expand_period` → `expand_account` → `map_lines`.
4. **No shortcuts**: Skipping any step in this chain voids candidate operations.


## Critical Workflow Rules

1. **Prioritize Target Output Alignment**
   - Verify the requested deliverable (e.g., `mapped_rows`) before selecting tools.
   - Avoid tools that produce unrelated outputs (e.g., `store_totals` when `mapped_rows` is required).

2. **Validate Prerequisites Before Tool Application**
   - Confirm all required inputs for a tool exist in `available_outputs`.
   - Example: `aggregate` requires grouped/mapped data (e.g., `mapped_rows`) to function.

3. **Inspect Early to Confirm Initial State**
   - Use `inspect` immediately to map available resources and required steps.
   - Plan processing sequence based on inspection results to avoid irreversible errors.


## Critical Workflow Steps
1. Confirm `base_worksheet` is present as starting_stock input
2. Execute `expand_account` to produce `account_expanded` output
3. Execute `expand_period` to generate `period_expanded` output
4. Use `expand_store` directly to generate required `store_expanded` output when it matches the deliverable
5. If missing, execute `load_dictionary` to produce `dictionary_attached`
6. Execute `map_lines` only after store expansion and dictionary attachment
7. Verify `store_expanded` is in available_outputs before invoking `publish`
8. Use `inspect` to confirm worksheet state at decision points
9. Publication ends the order when required output is achieved


## Verification Checkpoints
- Ensure `account_expanded`, `period_expanded`, and `store_expanded` are in available_outputs before publication
- Confirm no prior processing conflicts with supplier-provided batch data
- Verify work units remain sufficient for required operations
- Always confirm `dictionary_attached` exists before mapping
- Avoid redundant operations by reusing already-expanded groups
- Use `inspect` to audit resource usage and operation history when dependencies are unclear


## Tool Effects Awareness
Destructive operations:
- `map_lines`: Replaces source_rows with mapped_rows
- `aggregate`: Replaces mapped_rows with store_totals
Always confirm these operations are needed before execution
