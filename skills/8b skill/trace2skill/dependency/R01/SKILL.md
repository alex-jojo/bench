# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## Critical Workflow Steps
1. **Always load dictionaries first** using `load_dictionary` before expanding groups
2. **Verify available outputs** with `inspect` before processing
3. **Follow dependency order**: dictionary → expand → map → aggregate
4. **Check prerequisites** for each operation (e.g., account expansion requires dictionary attachment)
5. **Use `inspect` after each step** to confirm required outputs exist

## Best Practices
- **Direct targeting**: Identify exact outputs (e.g., `period_expanded`) and apply corresponding tools immediately.
- **Process groups sequentially**: Expand parent groups (e.g., period) before child groups (e.g., store) to unlock layered data.
- **Minimize operations**: Avoid redundant steps; prioritize direct processing over inspection for single-output tasks.

## Failure Prevention
- **DO NOT** execute operations without verifying prerequisites
- **DO NOT** skip `inspect` steps
- **DO NOT** reorder core operations (dictionary → expansion → mapping)

## Critical Workflow Checks
1. **Prerequisite Verification**: Use `inspect` before calling `map_lines` to confirm `source_rows` exists in available_outputs
2. **Expansion Priority**: Complete `expand_account`, `expand_period`, and `expand_store` before mapping operations
3. **Output Prioritization**: Always check starting_stock and available_outputs before applying operations that produce outputs. Prioritize generating required deliverables like `source_rows` before voiding operations
4. **Tool Sequence**: Never invoke tools with missing prerequisites; always validate inputs first
5. **Publication Requirements**: Complete all required outputs (e.g., `mapped_rows`, `store_totals`) before publishing. Verify `dictionary_attached` exists before processing


## Key Workflow Steps

1. Verify starting_stock and target deliverables
2. Expand required groups (account/period/store)
3. Load dictionary (`load_dictionary`) and index accounts (`index_accounts`)
4. Map lines (`map_lines`) using indexed accounts
5. Aggregate results (`aggregate`) for store_totals
6. Inspect final state before publishing
7. Publish only when all deliverable outputs are present

- [workflow-patterns](references/workflow-patterns.md)

## File references/workflow-patterns.md

### Prerequisite Validation Pattern
Before applying any tool:
1. Check available_outputs for required inputs
2. Confirm no prior operations have voided the candidate
3. Ensure all dependencies in public rules are satisfied

### Required Processing Sequence
1. Expand groups (account/period/store)
2. Index accounts with `index_accounts`
3. Map lines with `map_lines`
4. Aggregate results with `aggregate`

### Pre-Publish Checklist
- All target outputs must exist
- No processing steps may have failed
- Worksheet matches delivery requirements

### Expansion Guidance
- Expansion requires the group to be explicitly exposed in the worksheet's structure
- Prioritize operations that generate required outputs (e.g., `store_expanded`) to avoid voiding the candidate due to missing prerequisites

