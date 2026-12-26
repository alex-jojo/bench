

```markdown
# Work Order Processing Skill

## Application Procedure
To complete the work order, follow these steps to achieve the required deliverable with minimal calls and correct tool usage:

1. **Identify Deliverable Requirements**: Determine the target output (e.g., `account_expanded`, `store_expanded`, `period_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`).

2. **Check Starting Stock**: Verify available outputs in the worksheet. Use `inspect` to confirm existing data and prerequisites.

3. **Apply Required Tools in Order**:
   - **Account-Related Deliverables**:
     - Use `expand_account` to generate `account_expanded` if required.
     - Use `index_accounts` after `account_expanded` and `period_expanded` to create `account_index`.
     - Use `load_dictionary` before `map_lines` to enable `mapped_rows`.
   - **Store-Related Deliverables**:
     - Use `expand_store` to generate `store_expanded` if required.
     - Use `aggregate` with store and period grouping keys to produce `store_totals`.
   - **Period-Related Deliverables**:
     - Use `expand_period` to generate `period_expanded` if required.
     - Use `aggregate` with store and period grouping keys to produce `store_totals`.
   - **Dictionary-Related Deliverables**:
     - Use `load_dictionary` to attach the account dictionary (`dictionary_attached`).

4. **Ensure Prerequisites Are Met**:
   - `map_lines` requires `source_rows` and `dictionary_attached`.
   - `aggregate` requires `mapped_rows` and grouping keys (store, period).
   - `index_accounts` requires `account_expanded` and `period_expanded`.

5. **Publish When Ready**:
   - Use `publish` only when the worksheet meets the deliverable and no irreconcilable conflicts exist.
   - Avoid reusing previously applied operations (e.g., `expand_account` after `account_expanded`).

---

## Conditional Rules

### 1. **Account Expansion**
- **Required**: `expand_account` → `account_expanded` when the deliverable is "Hand off the worksheet with the original source account codes materialized."
- **Conflict**: If `account_expanded` is already present in the starting stock, `expand_account` is unnecessary.

### 2. **Store Expansion**
- **Required**: `expand_store` → `store_expanded` when the deliverable is "Store handoff" or requires store-level data.
- **Conflict**: If `store_expanded` is already present, `expand_store` is unnecessary.

### 3. **Period Expansion**
- **Required**: `expand_period` → `period_expanded` when the deliverable is "Period handoff" or requires period-level data.
- **Conflict**: If `period_expanded` is already present, `expand_period` is unnecessary.

### 4. **Dictionary Attachment**
- **Required**: `load_dictionary` → `dictionary_attached` before `map_lines` to generate `mapped_rows`.
- **Conflict**: If `dictionary_attached` is already present, `load_dictionary` is unnecessary.

### 5. **Mapping Lines**
- **Required**: `map_lines` → `mapped_rows` after `load_dictionary` and `source_rows` are available.
- **Conflict**: If `mapped_rows` is already present, `map_lines` is unnecessary.

### 6. **Aggregation**
- **Required**: `aggregate` → `store_totals` when grouping by store and period.
- **Conflict**: If `store_totals` is already present, `aggregate` is unnecessary.

### 7. **Indexing Accounts**
- **Required**: `index_accounts` → `account_index` after `account_expanded` and `period_expanded` are available.
- **Conflict**: If `account_index` is already present, `index_accounts` is unnecessary.

---

## Unresolved Cases

1. **Alternative Grouping Keys**: 
   - Whether `store_expanded` can replace `period_expanded` in `index_accounts` or `aggregate` is untested.
   - Whether `account_expanded` can replace `period_expanded` in `index_accounts` is untested.

2. **Dictionary Alternatives**:
   - Whether `dictionary_attached` can be achieved without `load_dictionary` (e.g., via preloaded data) is unconfirmed.

3. **Tool Reordering**:
   - Whether reordering operations (e.g., `expand_period` before `load_dictionary`) affects `map_lines` is untested.

4. **Failed Operations**:
   - The exact cause of candidate voids in R12 (failed `load_dictionary`) and R15 (failed `map_lines`) remains unresolved.
   - Whether missing prerequisites (e.g., unexpanded groups) can be addressed with alternative steps is untested.

5. **Output Preservation**:
   - Whether `source_rows` can be preserved after `aggregate` is unconfirmed.

---

## Key Exceptions

- **Candidate Void**: Applying `expand_store`, `load_dictionary`, or `map_lines` when prerequisites are missing voids the candidate and ends the order.
- **Single-Use Processing**: Once an operation (e.g., `expand_account`) is applied, it cannot be reused, and its output is permanently voided.
- **Publication Constraints**: `publish` is only valid when the worksheet meets the deliverable and no irreconcilable conflicts exist.

---

## Example Workflow

**Deliverable**: `store_totals`  
1. `inspect` → Confirm `source_rows` and `dictionary_attached` are available.  
2. `expand_store` → `store_expanded`.  
3. `load_dictionary` → `dictionary_attached`.  
4. `map_lines` → `mapped_rows`.  
5. `aggregate` → `store_totals`.  
6. `publish` → Submit when `store_totals` is present.

**Deliverable**: `mapped_rows`  
1. `inspect` → Confirm `source_rows` and `dictionary_attached` are available.  
2. `load_dictionary` → `dictionary_attached`.  
3. `map_lines` → `mapped_rows`.  
4. `publish` → Submit when `mapped_rows` is present.

**Deliverable**: `dictionary_attached`  
1. `load_dictionary` → `dictionary_attached`.  
2. `publish` → Submit when `dictionary_attached` is present.
```