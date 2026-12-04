---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories, emphasizing prerequisite dependency management, tool efficiency, and verification validation. Apply proven strategies from recorded success patterns, including ordered expansion sequences, output reuse, and pre-publication deliverable validation.


## New Section

## Critical Workflow Guidelines

### Ordered Processing Sequence
1. **Expand period first**: Use `expand_period` to establish temporal context before loading dictionaries or expanding store/account groups.
2. **Store then account**: Expand store groups before account groups to unlock hierarchical dependencies.
3. **Index and dictionary load**: Execute `index_accounts` and `load_dictionary` before `map_lines` to ensure reference data is available.
4. **Map before aggregate**: Produce `mapped_rows` via `map_lines` before using `aggregate` for store totals.

### Output Reuse Strategy
- Inspect `available_outputs` first. Reuse pre-existing outputs like `account_index` and `store_expanded` to avoid redundant processing.
- Confirm required deliverables (e.g., `mapped_rows`, `store_totals`) exist in `available_outputs` before publishing.

### Prerequisite Verification
- Use `inspect` to confirm exposed groups (e.g., period/store) before expansion operations
- Validate required inputs exist (e.g., `dictionary_attached` for `expand_account`)
- Skip non-essential operations unless explicitly required by deliverables
- Map dependencies explicitly: `index_accounts` → `account_index` → `load_dictionary`
- Verify all required outputs exist in `available_outputs` before applying operations

### Resource Prioritization
- Avoid redundant processing of operations already present in `starting_stock`
- Focus on expansions (e.g., `expand_store`) only if explicitly required by deliverables
- Use `inspect` to confirm no work units remain before final `publish`

### Inspection Checkpoints
- Before high-risk operations (e.g., `expand_account`):
  - Confirm prerequisites via `inspect`
  - Validate `available_outputs` contains required structural elements
  - Ensure no work units remain to avoid failed operations

### Validation Checkpoints
- Use `inspect` to verify prerequisites (e.g., `source_rows` availability) after each operation.
- Avoid applying operations with missing dependencies (e.g., mapping before index creation).
- Publish only when the worksheet meets deliverable requirements and no incomplete steps remain.