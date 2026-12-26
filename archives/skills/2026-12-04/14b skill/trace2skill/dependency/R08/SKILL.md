# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Strictly follow dependencies: verify required outputs against the target, sequence expansions to satisfy deliverables, validate prerequisites with inspect, ensure minimal processing to meet deliverables without overwriting existing outputs, and prioritize direct execution of required tools.


## Critical Workflow Steps
1. **Verify exposed groups first**: Use `inspect` to confirm target groups (account/period/store) are exposed in `available_outputs` before expansion.
2. **Validate prerequisites explicitly**: Map required outputs (e.g., `account_expanded`) to their prerequisites (e.g., exposed account groups) and validate sequentially.
3. **Follow dependency chains**: Process in this order: `expand_store` → `map_lines` → `aggregate` (if needed). Never assume source_rows availability; they require explicit group expansion.
4. **Use inspection proactively**: Call `inspect` after loading dictionaries/indexes, before irreversible operations, and between critical steps to confirm worksheet state.
5. **Align with deliverable requirements**: Identify target outputs (e.g., `dictionary_attached`) and work backward to determine necessary steps; avoid unrelated expansions unless directly contributing to deliverables.


## Failure Prevention Checklist
- [ ] After `load_dictionary`, inspect for exposed account/period/store groups
- [ ] Before expansion, confirm target group is exposed and output does not already exist
- [ ] Ensure `mapped_rows` exists before `expand_store` or `aggregate`
- [ ] Follow sequence: `expand_store` → `map_lines` → `aggregate` (if needed)
- [ ] Avoid redundant operations (e.g., re-expanding already expanded groups)
- [ ] Use `inspect` between steps to validate output availability and resource status


## Best Practices
- **Prioritize Required Outputs**: Directly address the explicitly required output (e.g., "account_expanded") without unnecessary steps.
- **Leverage Existing Outputs**: Reuse pre-supplied outputs like "account_index" to avoid redundant operations and preserve work units.
- **Confirm Completion Before Submission**: Verify all required outputs are met (e.g., via `inspect`) before finalizing with `publish`.
- **Verify Initial State**: Use `inspect` first to confirm target outputs (e.g., "dictionary_attached") are missing before taking action.
- **Direct Execution**: Execute the single tool that directly fulfills the deliverable (e.g., `load_dictionary` for dictionary attachment) without unnecessary intermediates.
- **Immediate Publication**: Submit the worksheet as soon as the required output is achieved (e.g., after `store_expanded`). Avoid redundant operations to minimize resource use.


## Processing Priorities
1. **Direct Group Expansion**: If the target output matches a group expansion result (e.g., `store_expanded`), expand the required group directly without intermediate steps like mapping or aggregation.
2. **Sequential Expansion Order**: When multiple expansions are required, expand groups in this order: period → account → store. This ensures prerequisite outputs are available for subsequent steps.
3. **Apply Mapping Early for Row-Level Deliverables**: If the deliverable requires row-level transformations, apply `map_lines` immediately after unlocking source data to produce `mapped_rows` directly.


## Key Strategies
1. **Prerequisite Dependency Chain**: Always create foundational outputs first (e.g., `account_index` and `dictionary_attached`) before executing downstream operations like `map_lines`.
2. **Targeted Output Optimization**: Generate only the minimal required outputs (e.g., `mapped_rows`) without unnecessary intermediate steps like aggregation or expansion.
3. **Resource-Aware Execution**: Verify remaining work units before final publication to ensure critical steps complete successfully.


## Expansion and Inspection
1. **Expand groups in sequence**: Prioritize expanding period → account → store groups to unlock nested dependencies.
2. **Inspect worksheet state**: After each operation, use `inspect` to check if required outputs (like source_rows) are already available.


## Redundancy Avoidance and Immediate Publishing
1. **Avoid redundant processing**: Skip tools like `map_lines` or `aggregate` if deliverables are already complete to save work units.
2. **Publish immediately when requirements are met**: After generating the final required output (e.g., `account_index`), use `publish` immediately to complete the task. Avoid redundant steps by validating deliverables as soon as they are available.


## Validation Checkpoints
- Verify that the target output matches an available expansion result before proceeding.
- Confirm that all prerequisite groups (e.g., period, account) are expanded before attempting dependent expansions.
- Inspect the worksheet after each operation to ensure it aligns with the target deliverable.
- Validate workflow dependencies: Ensure all prerequisites (e.g., expanded groups, indexed accounts) are completed before applying aggregation or publication steps.
- **Check Starting Stock First**: Check starting_stock for pre-existing required outputs before initiating new operations to avoid redundant calls.

- See [workflow patterns](references/workflow-patterns.md) for common dependency chains and verification steps


## File references/workflow-patterns.md

# Workflow Patterns

## Dependency Chains
- **Expansion**: `expand_store` → `map_lines` → `aggregate`
- **Indexing**: `load_dictionary` → `index_accounts` (requires `dictionary_attached`)

## Verification Checkpoints
- Always inspect before expansion/mapping
- Confirm `mapped_rows` before aggregation
- Validate `store_expanded` before publishing

## Processing Priorities
- Direct group expansion for deliverables
- Sequential expansion: period → account → store
- Map early for row-level deliverables

