# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing rules from work-order histories. Prioritize target outputs, verify availability before submission, avoid redundant operations, and respect data dependencies to complete work orders efficiently.

- Explicitly check for prerequisite outputs before applying operations
- Reuse existing worksheet outputs to avoid redundant processing
- Prioritize the minimal steps required to achieve the target deliverable

## Error Prevention Checklist
- ❌ Do not apply operations with missing prerequisites (e.g., mapping without an account index)
- ❌ Do not re-expand groups already present in `starting_stock`
- ✅ Always verify available outputs via `inspect` before proceeding
- ✅ Confirm the target deliverable matches the worksheet's required output
- ✅ Ensure work units are sufficient for planned actions
- ✅ Use `inspect` after each operation to check when deliverables like `source_rows` become available

## Reference Materials
- [Workflow Patterns](references/workflow-patterns.md): Dependency chains, error recovery, and advanced sequencing
- [Dependency Validation Patterns](references/dependency-validation.md): Prerequisite checks and inspection workflows
- [End-to-End Workflow Planning](references/workflow-planning.md): Deliverable requirements and planning checklists

## Best Practices

### Target-Driven Tool Selection
Identify the required final output (e.g., `account_expanded`) and apply the corresponding tool (`expand_account`) immediately. Skip tools that do not contribute to the target deliverable.

### Direct Output Prioritization
Always select operations that directly produce the named deliverable (e.g., `store_expanded`). Avoid intermediate steps unless required by dependencies.

### Ordered Group Expansion
Prioritize expanding groups that directly fulfill the deliverable's requirements. Respect worksheet structure dependencies (e.g., expand account groups before store groups if required by the worksheet structure).

### Immediate Publication
Publish as soon as required outputs are confirmed in `available_outputs`. Avoid redundant processing after deliverable requirements are met.

### Output Validation
After each operation, verify required outputs are present in `available_outputs`. Use the `inspect` tool if needed to confirm worksheet state before publication.

### Starting Stock Utilization
Use pre-supplied worksheet elements (e.g., `dictionary_attached`, `base_worksheet`) as prerequisites for processing. These elements are already available in `starting_stock` and should be used to avoid redundant operations.

### Dependency Verification
Ensure required inputs like `source_rows` are available before executing downstream operations. For example, expand period groups first to expose source data needed for mapping.

### Deliverable Verification
Explicitly generate the required deliverable (e.g., `mapped_rows`) and confirm its presence in `available_outputs` before calling `publish`.

## Key Processing Principles

1. **Prerequisite Validation**: Always verify that required inputs (e.g., `dictionary_attached`, `account_index`) are present before applying dependent operations.
2. **Output Reuse**: Avoid re-expanding groups (account/period/store) already present in `starting_stock` unless explicitly required.
3. **Target Focus**: Complete only the operations necessary to produce the requested deliverable, avoiding unrelated processing like unnecessary aggregation.

## Critical Workflow Steps
1. **Process dependencies first**: Always index accounts (`index_accounts`) before mapping lines (`map_lines`), and ensure prerequisites are met before aggregation.
2. **Check starting stock first**: Use `inspect` to verify if outputs like `account_expanded` or `dictionary_attached` already exist to avoid redundant processing.
3. **Validate completion**: Confirm `store_totals` exists and matches the deliverable requirements before calling `publish`.
4. **Hierarchical Expansion Order**: Expand account groups before store groups, and period groups last to unlock required outputs.
5. **Target Exact Outputs**: Directly target deliverables like `dictionary_attached` using appropriate tools (e.g., `load_dictionary`) without unnecessary expansions.
6. **Publish Immediately**: Submit the worksheet as soon as the required output is achieved, avoiding extra steps.


## File references/dependency-validation.md

---
name: dependency-validation
description: How to validate operation prerequisites
---
# Dependency Validation Patterns

## Critical Prerequisite Checks
1. **Before `map_lines`**: Confirm `account_index` exists via `inspect`
2. **Before `aggregate`**: Verify `mapped_rows` is available
3. **After `load_dictionary`**: Check if `index_accounts` has been executed

## Inspection Checklist
Run `inspect` to verify:
- Available outputs match required inputs
- No prior operations have voided the candidate
- Work units are sufficient for remaining steps

## Example Workflow
```plaintext
inspect → load_dictionary → index_accounts → map_lines → aggregate → publish
```


## File references/workflow-patterns.md

# Workflow Patterns
Detailed dependency chains, error recovery patterns, and advanced sequencing strategies for complex work orders.

## File references/workflow-planning.md

---
name: workflow-planning
description: End-to-end deliverable planning
---
# End-to-End Workflow Planning

## Deliverable Requirements
For outputs needing `store_totals`:
1. Ensure dictionary is attached (`dictionary_attached`)
2. Build account index (`account_index`)
3. Map rows (`mapped_rows`)
4. Aggregate by store (`store_totals`)

## Planning Checklist
- [ ] Verify all prerequisite operations are completed
- [ ] Confirm no missing steps in the data pipeline
- [ ] Use `inspect` before critical operations
- [ ] Publish only when deliverable is fully complete

## Common Failure Points
- Skipping `index_accounts` before `map_lines`
- Publishing before `aggregate` completes
- Overlooking work unit limits during planning


