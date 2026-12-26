---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


### Critical Validation Checkpoints
1. Use `inspect` before `map_lines` to confirm `dictionary_attached` exists
2. Verify `mapped_rows` and `store_totals` are generated before `publish`
3. Always validate output availability for dependent operations

### Critical Workflow Steps
- Always verify tool outputs match deliverables (e.g., use `map_lines` for `mapped_rows`, not `aggregate`
- Prioritize required outputs (e.g., `map_lines`) over optional aggregations
- Expand account, period, and store groups in sequence
- Confirm `store_expanded` exists before proceeding
- Execute tools in dependency order: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate`

### Pre-Publication Validation
1. Inspect initial state and confirm all required outputs (e.g., `dictionary_attached`, `account_index`) exist
2. Validate deliverables remain intact after each operation
3. Only publish when `store_totals` and all requested outputs are in `available_outputs`
4. Avoid operations that overwrite required outputs unless explicitly needed


## Learning objective

## Critical Dependency Checks

### Core Requirements
1. **Prerequisite Validation**: Always verify `available_outputs` contains required dependencies (e.g., `mapped_rows`, `store_expanded`) before applying expansions or aggregations
2. **Sequence Enforcement**: Follow strict processing order - expand groups (`expand_store`, `expand_period`, etc.) → map lines using `map_lines` → aggregate results with `aggregate` to produce `store_totals`
3. **Redundancy Prevention**: Do not reapply supplier-performed operations; check initial state and `starting_stock` for existing outputs
4. **State Inspection**: Use `inspect` after tool execution to confirm outputs; never call `publish` without verifying all required deliverables
5. **Candidate Validation**: Check `candidate_void` status after each operation to prevent invalid processing

### Workflow Sequence
map_lines → expand_account/period/store → aggregate

### Validation Checklist
- Confirm `dictionary_attached` exists before processing
- Validate output availability before critical actions
- Reorder operations only when independent legal operations are confirmed

## Learning objective

## Critical Workflow Steps
1. Inspect initial state to confirm 'account_index' and 'base_worksheet' are available
2. Check for 'dictionary_attached' in available_outputs
3. If missing, perform 'load_dictionary' to create it
4. Expand period, account, and store groups sequentially
5. Map lines using dictionary with source_rows
6. Validate 'mapped_rows' meets delivery requirements
7. Publish immediately after achieving target output and verifying all prerequisites