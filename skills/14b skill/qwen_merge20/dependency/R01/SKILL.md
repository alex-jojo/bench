

```markdown
# Unified Skill: Task Execution with Prerequisite Validation

## Application Procedure
1. **Identify Deliverable**: Determine the required output (e.g., `period_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`, `source_rows`, `account_expanded`).
2. **Validate Starting Stock**: Check `available_outputs` for pre-existing required outputs (e.g., `account_index`, `dictionary_attached`, `source_rows`).
3. **Execute Required Steps**:
   - **For `period_expanded`**: Apply `expand_period` directly if no prerequisites are missing.
   - **For `store_expanded`**: Apply `expand_store` directly if no prerequisites are missing.
   - **For `account_expanded`**: Apply `expand_account` after ensuring `account_index` and `dictionary_attached` are present.
   - **For `mapped_rows`**: Execute `index_accounts` → `load_dictionary` → `map_lines` (if `source_rows` is missing, expand relevant groups first).
   - **For `store_totals`**: Execute `load_dictionary` → `map_lines` → `aggregate` (if `dictionary_attached` is missing).
   - **For `source_rows`**: Expand `account`, `store`, and `period` groups sequentially (if not already expanded).
   - **For `dictionary_attached`**: Execute `load_dictionary` directly if not already present.
4. **Publish**: Confirm the deliverable output is in `available_outputs`, then execute `publish`.

---

## Conditional Rules

### Prerequisite Dependencies
- **`map_lines`** requires `source_rows` and `dictionary_attached` (observed failure in R15, R16).
- **`aggregate`** requires `mapped_rows` (observed failure in R17).
- **`expand_account`** requires `account_index` and `dictionary_attached` (observed failure in R13).
- **`index_accounts`** requires `account_expanded` (observed failure in R14).
- **`load_dictionary`** must precede `map_lines` and `index_accounts` (observed failure in R12, R16).
- **`expand_store`** may require prior `expand_account` or `expand_period` (observed failure in R11).

### Output-Specific Workflows
- **`period_expanded`**: Directly apply `expand_period` (R01).
- **`store_expanded`**: Directly apply `expand_store` (R02).
- **`account_expanded`**: Apply `expand_account` after `account_index` and `dictionary_attached` (R09).
- **`mapped_rows`**:
  - If `account_index` is present: `load_dictionary` → `expand_account` → `map_lines` (R05).
  - If `account_index` is missing: `index_accounts` → `load_dictionary` → `expand_account` → `map_lines` (R06).
- **`store_totals`**: `load_dictionary` → `map_lines` → `aggregate` (R07).
- **`source_rows`**: Expand `account`, `store`, and `period` groups (R08).
- **`dictionary_attached`**: Apply `load_dictionary` directly (R04).

---

## Unresolved Cases
1. **Order of Operations**: 
   - Is `load_dictionary` strictly required before `index_accounts` (R12)? Uncertain.
   - Can `expand_store` be applied without prior `expand_account` or `expand_period` (R11)? Unconfirmed.
2. **Redundant Steps**:
   - Are `expand_period` or `expand_store` ever required for `mapped_rows` (R05, R10)? Untested.
   - Can `source_rows` be preserved after `map_lines` (R20)? Unconfirmed.
3. **Alternative Paths**:
   - Could `map_lines` bypass `expand_account` if `source_rows` are already exposed (R15)? Unproven.
   - Is `dictionary_attached` always required for `map_lines` (R16)? Unconfirmed in cases with `account_index`.

---

## Notes
- **Single-Use Processing**: Any tool applied without prerequisites voids the candidate (e.g., R11, R13, R17).
- **Resource Management**: Always inspect `available_outputs` and remaining work units before irreversible actions (R01, R15).
- **Publication**: Only publish when the exact deliverable output is present in `available_outputs` (R18, R20).
- **Generalization**: This skill assumes standard workflows but may require adaptation for edge cases (e.g., nested groups, non-standard dependencies).
```