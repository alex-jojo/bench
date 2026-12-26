

# Skill: Ordered Expansion and Mapping Workflow for Worksheet Deliverables

## Application Procedure
1. **Inspect** the worksheet to determine available outputs and required deliverables.
2. **Sequence Expansions**: Expand groups in the order `store` → `account` → `period` if needed to unlock nested data.
3. **Attach Dictionary**: Use `load_dictionary` if the deliverable requires mapping or indexing.
4. **Map Lines**: Apply `map_lines` only after `source_rows` and `dictionary_attached` are available.
5. **Aggregate**: Use `aggregate` only after `mapped_rows` is produced.
6. **Publish** when the required deliverable is fully met (e.g., `source_rows`, `mapped_rows`, `store_totals`, `dictionary_attached`).

---

## Conditional Rules

### Required Deliverable: `store_expanded`
- **Action**: Apply `expand_store` directly.
- **Prerequisites**: None required if `store_expanded` is not nested under other groups.
- **Exception**: If `store_expanded` is nested under `account` or `period`, expand those groups first.

### Required Deliverable: `account_expanded`
- **Action**: Expand `store` first (via `expand_store`), then `account` (via `expand_account`).
- **Prerequisite**: `store_expanded` must be available before `account_expanded` can be produced.
- **Exception**: If `account_expanded` is already in `starting_stock`, skip expansions.

### Required Deliverable: `period_expanded`
- **Action**: Expand `store` → `account` → `period` sequentially.
- **Prerequisite**: `source_rows` must be available (via `expand_period` or other expansions).
- **Exception**: If `period_expanded` is already in `starting_stock`, skip expansions.

### Required Deliverable: `mapped_rows` (Reporting-line detail)
- **Action**: 
  1. Ensure `source_rows` is available (via `expand_period` or other expansions).
  2. Call `load_dictionary` to attach the account dictionary.
  3. Apply `map_lines` to assign reporting lines.
- **Prerequisites**: 
  - `source_rows` must be present.
  - `dictionary_attached` must be available (via `load_dictionary`).
- **Exception**: If `mapped_rows` is already in `starting_stock`, skip steps.

### Required Deliverable: `store_totals` (Aggregation)
- **Action**: 
  1. Ensure `mapped_rows` is available (via `map_lines`).
  2. Apply `aggregate` to produce `store_totals`.
- **Prerequisites**: `mapped_rows` must be present.
- **Exception**: If `store_totals` is already in `starting_stock`, skip aggregation.

### Required Deliverable: `dictionary_attached`
- **Action**: Call `load_dictionary` directly.
- **Prerequisite**: No prior expansions or mappings are required.
- **Exception**: If `dictionary_attached` is already in `starting_stock`, skip `load_dictionary`.

---

## Unresolved Cases

### 1. **Order of Expansions**
- **Uncertainty**: Does the order `account` → `store` → `period` work for unlocking `source_rows`? Trajectory R08 suggests `store` → `account` → `period` is valid, but other sequences are untested.

### 2. **Dictionary Attachment Dependencies**
- **Uncertainty**: Is `load_dictionary` always required for `map_lines`? Trajectory R16 shows failure without it, but it’s unclear if this dependency holds universally or depends on worksheet configuration.

### 3. **Source Rows Availability**
- **Uncertainty**: Can `source_rows` be generated without `map_lines` or expansions? Trajectory R11 suggests `map_lines` might be required, but this is not confirmed.

### 4. **Redundant Expansions**
- **Uncertainty**: Are expansions like `expand_store` redundant if `store_expanded` is already in `starting_stock`? Trajectory R07 shows this is valid, but it’s unclear if skipping expansions risks missing nested data.

### 5. **Mapping vs. Aggregation**
- **Uncertainty**: Does `map_lines` overwrite `source_rows`? Trajectory R20 shows this can invalidate deliverables requiring `source_rows`, but it’s unclear if this is a universal behavior.

---

## Notes
- **Work Unit Constraints**: Each action costs 1 work unit. Avoid redundant steps to conserve resources.
- **Publication**: Only call `publish` when the deliverable is fully met and no further processing is required.
- **Voided Candidates**: Failed actions (e.g., `expand_period` after `expand_store` in R13) permanently end the order. Always verify prerequisites before applying tools.