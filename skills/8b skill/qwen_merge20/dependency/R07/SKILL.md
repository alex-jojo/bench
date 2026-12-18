

# Skill: Comprehensive Work Order Processing for Deliverable Fulfillment

## Application Procedure
1. **Inspect** the worksheet to determine available outputs and remaining resources.
2. **Check the required deliverable** (e.g., `period_expanded`, `store_totals`, `mapped_rows`, etc.).
3. **Apply the following conditional rules** in order of precedence to fulfill the deliverable with minimal calls.
4. **Publish** once the deliverable is met, ensuring all prerequisites are satisfied.

---

## Conditional Rules

### 1. **Direct Expansion for Simple Deliverables**
- **If** the required output is `period_expanded` and `base_worksheet` is available:
  - **Do**: `expand_period` → `publish`.
  - **Why**: Direct expansion satisfies the deliverable without dependencies (R01).

- **If** the required output is `account_expanded` and `dictionary_attached` is present:
  - **Do**: `expand_account` → `publish`.
  - **Why**: No prerequisites beyond the base worksheet (R02).

- **If** the required output is `store_expanded` and `base_worksheet` is available:
  - **Do**: `expand_period` → `expand_account` → `expand_store` → `publish`.
  - **Why**: Prerequisites for `store_expanded` are period and account expansions (R03).

---

### 2. **Indexing and Mapping for Complex Deliverables**
- **If** the deliverable is `account_index`:
  - **Do**: Ensure `dictionary_attached` is present (via `load_dictionary` if missing) → `index_accounts` → `publish`.
  - **Why**: `index_accounts` requires a pre-attached dictionary (R12).

- **If** the deliverable is `mapped_rows`:
  - **Do**:
    1. If `dictionary_attached` is missing: `load_dictionary`.
    2. If `source_rows` are missing: `expand_period` → `expand_account` → `expand_store`.
    3. Ensure `account_index` is present (via `index_accounts` if missing).
    4. `map_lines` → `publish`.
  - **Why**: Mapping requires source rows, an account index, and expanded groups (R05, R10, R15).

- **If** the deliverable is `store_totals`:
  - **Do**:
    1. Ensure `dictionary_attached` is present (via `load_dictionary` if missing).
    2. `index_accounts` → `map_lines` → `aggregate` → `publish`.
  - **Why**: Aggregation depends on mapped rows (R07, R17).

---

### 3. **Unlocking Source Rows**
- **If** `source_rows` is required:
  - **Do**: `expand_period` → `expand_account` → `expand_store` → `publish`.
  - **Why**: These expansions unlock source rows (R08, R20).

---

### 4. **Critical Dependencies**
- **If** `map_lines` is required:
  - **Do**:
    1. Ensure `account_index` is present (via `index_accounts` if missing).
    2. Ensure `source_rows` are available (via expansions if missing).
    3. `map_lines` → `publish`.
  - **Why**: Mapping fails without these prerequisites (R15, R16).

- **If** `expand_store` is required:
  - **Do**:
    1. Ensure `expand_account` is completed (via `expand_account` if missing).
    2. `expand_store` → `publish`.
  - **Why**: Store expansion depends on account expansion (R13).

---

### 5. **Redundancy and Failures**
- **If** `dictionary_attached` is already present:
  - **Do not** call `load_dictionary` (it voids the candidate; R14).
- **If** a step fails (e.g., `map_lines` without `source_rows`):
  - **Do**: Re-evaluate prerequisites and retry the required step (R15).

---

## Unresolved Cases

1. **Order of Expansions**: While `expand_period` and `expand_account` are prerequisites for `store_expanded`, the exact sequence (e.g., period before account) may vary depending on data structure (R03, R13).

2. **Aggregation Necessity**: If a deliverable requires both `mapped_rows` and `store_totals`, `aggregate` may be needed. However, premature use of `aggregate` without `mapped_rows` voids the candidate (R17).

3. **Redundant Steps**: If `source_rows` are already available, expansions like `expand_store` may be unnecessary. However, this depends on the worksheet’s initial state (R08, R20).

4. **Dictionary Attachment**: If `dictionary_attached` is absent initially, `load_dictionary` is required. However, this skill does not generalize to workflows where the dictionary is preloaded (R09, R12).

5. **Tool Reuse**: Once a tool (e.g., `expand_store`) is applied, it cannot be reused. This may affect workflows requiring multiple expansions (R03, R13).

---

## Notes
- **Prerequisites are critical**: Always verify `dictionary_attached`, `account_index`, and `source_rows` before invoking dependent tools.
- **Minimize calls**: Use `inspect` to avoid redundant steps (e.g., skipping `load_dictionary` if `dictionary_attached` is already present).
- **Failure is evidence**: A failed submission invalidates the current path for the observed case but does not generalize to other instances.