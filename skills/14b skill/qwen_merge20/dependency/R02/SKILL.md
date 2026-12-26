

# Skill: Worksheet Processing Workflow for Deliverable Fulfillment

## Application Procedure

1. **Inspect the worksheet** to determine:
   - Required deliverable (e.g., `account_expanded`, `mapped_rows`, `store_totals`)
   - Available outputs in `starting_stock`
   - Remaining work units and processing tools

2. **Apply operations in sequence** based on deliverable requirements:
   - **For `account_expanded`**:
     - Apply `expand_account` **only if** `account_expanded` is missing from `available_outputs`
     - Ensure `dictionary_attached` is present (via `load_dictionary` if missing)
   - **For `mapped_rows`**:
     - Ensure `dictionary_attached` is present (via `load_dictionary` if missing)
     - Apply `index_accounts` **before** `map_lines` to generate `account_index`
     - Ensure `source_rows` are available (via `expand_account` if missing)
   - **For `store_totals`**:
     - Apply `index_accounts` → `map_lines` → `aggregate` in sequence
     - Ensure `dictionary_attached`, `period_expanded`, and `store_expanded` are present
   - **For `period_expanded`**:
     - Apply `expand_period` directly (no prerequisites required)
   - **For `dictionary_attached`**:
     - Apply `load_dictionary` **only if** `dictionary_attached` is missing

3. **Publish** when the required deliverable is fully materialized in `available_outputs`.

4. **Avoid redundant operations**:
   - Do not reapply tools that have already produced their output (e.g., `expand_account` if `account_expanded` exists)
   - Skip `aggregate` if `store_totals` is not the deliverable
   - Skip `map_lines` if `mapped_rows` is not required (e.g., when `source_rows` is the deliverable)

---

## Conditional Rules

### 1. **Prerequisite Dependencies**
- `index_accounts` **requires** `dictionary_attached` to be present
- `map_lines` **requires** `source_rows` and `account_index` to be available
- `expand_account` **requires** `account_index` (produced by `index_accounts`) to generate `account_expanded`
- `expand_store` **requires** `mapped_rows` to be present (see R11)
- `load_dictionary` **must not be applied** if `dictionary_attached` is already in `starting_stock` (see R14)

### 2. **Order of Operations**
- **For `mapped_rows`**:
  - Sequence: `load_dictionary` → `index_accounts` → `expand_account` → `map_lines` → `publish`
- **For `store_totals`**:
  - Sequence: `load_dictionary` → `index_accounts` → `map_lines` → `aggregate` → `publish`
- **For `account_expanded`**:
  - Sequence: `load_dictionary` → `index_accounts` → `expand_account` → `publish`

### 3. **Output-Specific Constraints**
- If the deliverable is `source_rows`, **do not apply** `map_lines` (see R20)
- If the deliverable is `account_index`, ensure `expand_account` is applied **before** `index_accounts` (see R19)
- If the deliverable is `period_expanded`, apply `expand_period` **only** (see R01)

---

## Unresolved Cases

### 1. **Ambiguous Dependencies**
- Whether `expand_account` requires `dictionary_attached` or `account_index` as a prerequisite (see R12 vs. R13)
- Whether `load_dictionary` requires prior expansions (e.g., `expand_account`) to succeed (see R14)
- Whether `map_lines` can succeed without `account_index` (see R16)

### 2. **Unverified Alternatives**
- Can `expand_store` be applied before `map_lines` to generate `mapped_rows` (see R10)?
- Is `source_rows` implicitly available in `base_worksheet` without needing `expand_account` (see R15)?
- Could `aggregate` be applied before `map_lines` if `mapped_rows` is not required (see R17)?

### 3. **Context-Dependent Rules**
- Whether `expand_period` or `expand_store` are prerequisites for `expand_account` (see R08)
- Whether `dictionary_attached` in `starting_stock` is sufficient for `index_accounts` (see R12)
- Whether `source_rows` can be generated via `expand_store` or `expand_period` (see R15)

---

## Notes
- **Single-use processing** rules apply: reapplying a tool that has already produced its output voids the candidate.
- **Publication** is free in terms of work units but only succeeds when the deliverable is fully materialized.
- **Redundant inspections** (e.g., multiple `inspect` calls) do not affect the worksheet but consume work units.