

```markdown
# Skill: Materialize Required Outputs for Work Order Publication

## Application Procedure
1. **Identify Required Output**: Determine the deliverable's required output (e.g., `period_expanded`, `store_expanded`, `account_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`).
2. **Check Available Outputs**: Use `inspect` to verify existing outputs and prerequisites.
3. **Apply Necessary Tools in Sequence**:
   - For **period-related outputs**: Use `expand_period` to generate `period_expanded`.
   - For **store-related outputs**: Use `expand_period` followed by `expand_store` to generate `store_expanded`.
   - For **account-related outputs**: Use `expand_account` to generate `account_expanded` or `index_accounts` to generate `account_index`.
   - For **mapping/aggregation outputs**: Use `load_dictionary`, `index_accounts`, and `map_lines` in sequence to generate `mapped_rows`.
   - For **aggregation outputs**: Use `aggregate` after ensuring `map_lines` or `source_rows` are processed.
   - For **dictionary-related outputs**: Use `load_dictionary` to generate `dictionary_attached`.
4. **Publish**: Once the required output is available, use `publish` to submit the worksheet.

---

## Conditional Rules

### 1. **Period Expansion**
- **Required Output**: `period_expanded`
- **Action**: Apply `expand_period`.
- **Prerequisite**: No explicit prerequisites (but `period_expanded` is independent of other expansions).
- **Conflict Check**: If `store_expanded` is also required, `expand_period` must be applied first (as per R02).

### 2. **Store Expansion**
- **Required Output**: `store_expanded`
- **Action**: Apply `expand_period` followed by `expand_store`.
- **Prerequisite**: `period_expanded` must be present (as per R02).
- **Conflict Check**: If `account_expanded` is required, `expand_store` may be omitted if `store_expanded` is already in `starting_stock` (R05).

### 3. **Account Expansion**
- **Required Output**: `account_expanded`
- **Action**: Apply `expand_account`.
- **Prerequisite**: No explicit prerequisites (but `expand_account` may fail if `source_rows` or `dictionary_attached` are missing, as per R11).
- **Conflict Check**: If `account_index` is required, `index_accounts` must be applied after `expand_account` (R03).

### 4. **Mapping/Aggregation**
- **Required Output**: `mapped_rows` or `store_totals`
- **Action**:
  - For `mapped_rows`: Apply `load_dictionary` → `index_accounts` → `expand_account` → `map_lines`.
  - For `store_totals`: Apply `index_accounts` → `map_lines` → `aggregate`.
- **Prerequisite**: 
  - `load_dictionary` is required for `map_lines` (R06).
  - `source_rows` must be present for `index_accounts` (R12).
- **Conflict Check**: `map_lines` must precede `aggregate` (R15).

### 5. **Dictionary Attachment**
- **Required Output**: `dictionary_attached`
- **Action**: Apply `load_dictionary`.
- **Prerequisite**: No explicit prerequisites (but failure may occur if the dictionary is unattached, as per R14).
- **Conflict Check**: If `dictionary_attached` is missing, `map_lines` or `index_accounts` will fail (R06).

---

## Unresolved Cases

1. **Order of Expansions**:
   - Can `expand_account` be applied before `expand_period` or `expand_store` without failure? (R03, R11)
   - Can `expand_store` be applied first in sequences requiring `period_expanded`? (R02, R05)

2. **Alternative Sequences**:
   - Could `aggregate` replace `map_lines` for generating `store_totals`? (R07, R15)
   - Could `load_dictionary` be used in conjunction with `map_lines` without `index_accounts`? (R06, R15)

3. **Tool Failures**:
   - Why does `expand_account` fail in some cases (R13)? Is it due to missing `source_rows` or dictionary conflicts?
   - Why does `map_lines` fail in R15? Could it be due to unaligned data or missing validation steps?

4. **Prerequisite Dependencies**:
   - Does `store_expanded` require `period_expanded` for publication? (R02, R05)
   - Does `account_index` depend on `dictionary_attached` or `source_rows`? (R04, R19)

5. **Edge Cases**:
   - Can `publish` succeed without `account_expanded` if `store_expanded` is present? (R18)
   - Can `aggregate` produce `store_totals` without `map_lines`? (R07, R15)

---

## Notes
- **Single-Use Tools**: Once applied, tools like `expand_period`, `expand_store`, or `index_accounts` cannot be reapplied (R01, R03).
- **Publication Requirements**: `publish` is only valid if the required output is explicitly present in `available_outputs` (R01, R02, R03).
- **Work Unit Constraints**: Failed attempts cost calls but do not affect the worksheet (R01).
```