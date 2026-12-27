

```markdown
# Skill: Work Order Publication Guide

## Application Procedure
1. **Identify Required Output**: Determine the deliverable's required output from the worksheet (e.g., `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `account_expanded`).
2. **Check Available Outputs**: Use `inspect` to confirm the current worksheet's available outputs and previously applied operations.
3. **Apply Required Tools**: Execute the minimal sequence of tools to generate the required output, ensuring no redundant or irreversible operations.
4. **Publish**: Once the required output is present and no prerequisites are missing, use `publish` to submit the worksheet.

---

## Conditional Rules

### 1. **Period Expansion (`period_expanded`)**
- **Required**: If the deliverable requires `period_expanded`, **must** execute `expand_period`.
- **Conflict Resolution**: `expand_period` is the only tool producing `period_expanded`. No alternative tools (e.g., `aggregate`, `map_lines`) generate this output.
- **Exception**: If `period_expanded` is already present in the starting stock, `expand_period` is not required.

### 2. **Store Expansion (`store_expanded`)**
- **Required**: If the deliverable requires `store_expanded`, **must** execute `expand_store`.
- **Conflict Resolution**: `expand_store` is the only tool producing `store_expanded`. Skipping it voids the candidate.
- **Exception**: If `store_expanded` is already present, `expand_store` is not required.

### 3. **Account Expansion (`account_expanded`)**
- **Required**: If the deliverable requires `account_expanded`, **must** execute `expand_account`.
- **Conflict Resolution**: `expand_account` is the only tool producing `account_expanded`. Skipping it voids the candidate.
- **Exception**: If `account_expanded` is already present, `expand_account` is not required.

### 4. **Dictionary Attachment (`dictionary_attached`)**
- **Required**: If the deliverable requires `dictionary_attached`, **must** execute `load_dictionary`.
- **Conflict Resolution**: `load_dictionary` is the only tool producing `dictionary_attached`. Skipping it voids the candidate.
- **Exception**: If `dictionary_attached` is already present, `load_dictionary` is not required.

### 5. **Mapping Lines (`mapped_rows`)**
- **Required**: If the deliverable requires `mapped_rows`, **must** execute `map_lines` after:
  - `load_dictionary` (to attach the account dictionary)
  - `expand_account` (to open the account group)
- **Conflict Resolution**: `map_lines` cannot be applied without `load_dictionary` or `expand_account`. Skipping either voids the candidate.

### 6. **Aggregation (`store_totals`)**
- **Required**: If the deliverable requires `store_totals`, **must** execute `aggregate` after:
  - `map_lines` (to ensure `mapped_rows` are available)
  - `load_dictionary` (to link accounts to supplier records)
- **Conflict Resolution**: `aggregate` cannot be applied without `map_lines` or `load_dictionary`. Skipping either voids the candidate.

### 7. **Indexing Accounts (`account_index`)**
- **Required**: If the deliverable requires `account_index`, **must** execute `index_accounts` after:
  - `expand_account` (to open the account group)
- **Conflict Resolution**: `index_accounts` cannot be applied if `account_index` is already present in the starting stock. Reusing it voids the candidate.

---

## Resolved Cases
- **Period/Store/Account Expansion**: Required for publication if the deliverable depends on `period_expanded`, `store_expanded`, or `account_expanded`.
- **Dictionary Attachment**: Required for deliverables requiring `dictionary_attached`.
- **Mapping/Aggregation**: Required for deliverables requiring `mapped_rows` or `store_totals`, with dependencies on `load_dictionary` and `expand_account`.
- **Indexing**: Required for deliverables requiring `account_index`, but invalid if `account_index` is already present.

---

## Unresolved Cases
1. **Period Expansion Necessity**: Can `period_expanded` be derived without explicitly expanding the period group? Evidence rules this out, as only `expand_period` produces `period_expanded`.
2. **Alternative Paths for `store_totals`**: Could `store_totals` be generated without `map_lines` or `aggregate`? Unverified.
3. **Account Expansion Alternatives**: Can `account_expanded` be achieved without `expand_account`? Unverified.
4. **Dictionary Attachment Alternatives**: Can `dictionary_attached` be achieved without `load_dictionary`? Unverified.
5. **Reordering Operations**: Can `expand_store` or `expand_period` be reordered relative to `expand_account` without affecting publication? Unverified.

---

## Notes
- **Irreversible Operations**: Applying a tool already used (e.g., `index_accounts` when `account_index` is present) voids the candidate.
- **Minimal Calls**: Prioritize tools that directly produce the required output to minimize calls.
- **Publication Criteria**: `publish` is valid only when the worksheet meets the deliverable's required output and no prerequisites are missing.
```