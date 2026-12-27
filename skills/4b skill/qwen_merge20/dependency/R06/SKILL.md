

```markdown
# Skill: Work Order Execution for Deliverable Requirements

## Application Procedure
1. **Inspect** the worksheet to confirm available outputs and required deliverables.
2. **Determine** the target output (e.g., `account_expanded`, `period_expanded`, `store_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`).
3. **Apply tools** in the correct order to materialize the required output(s), ensuring no irreversible failures (e.g., `candidate_void`).
4. **Publish** the worksheet once the deliverable is met, ensuring all required outputs are present and no prerequisites are missing.

---

## Conditional Rules

### 1. **Expand Account Group (`expand_account`)**  
- **Applies to**: Deliverables requiring `account_expanded` (e.g., "Hand off the worksheet with original source account codes").  
- **Condition**: If `account_expanded` is not already present in the worksheet.  
- **Output**: Produces `account_expanded` directly.  
- **Note**: This is sufficient for some deliverables (e.g., R01, R06) but may not be required for others (e.g., R03, R08).

### 2. **Expand Period Group (`expand_period`)**  
- **Applies to**: Deliverables requiring `period_expanded` (e.g., "Store handoff").  
- **Condition**: If `period_expanded` is not already present.  
- **Output**: Produces `period_expanded` directly.  
- **Note**: Required for some deliverables (e.g., R02, R08) but may not be necessary for others (e.g., R06).

### 3. **Expand Store Group (`expand_store`)**  
- **Applies to**: Deliverables requiring `store_expanded` (e.g., "Store handoff").  
- **Condition**: If `store_expanded` is not already present.  
- **Output**: Produces `store_expanded` directly.  
- **Note**: Required for some deliverables (e.g., R03, R08) but may not be necessary for others (e.g., R06).

### 4. **Load Dictionary (`load_dictionary`)**  
- **Applies to**: Deliverables requiring `dictionary_attached` (e.g., "Deliver the batch index linking source account codes").  
- **Condition**: If `dictionary_attached` is not already present in the starting stock.  
- **Output**: Attaches the account dictionary to the worksheet.  
- **Note**: Required for some deliverables (e.g., R09, R10) but may not be necessary for others (e.g., R06).

### 5. **Index Accounts (`index_accounts`)**  
- **Applies to**: Deliverables requiring `account_index` (e.g., "Deliver the batch index linking source account codes").  
- **Condition**: If `account_index` is not already present.  
- **Output**: Produces `account_index` directly.  
- **Note**: Required for some deliverables (e.g., R04, R06) but may not be necessary for others (e.g., R01).

### 6. **Map Lines (`map_lines`)**  
- **Applies to**: Deliverables requiring `mapped_rows` (e.g., "Assign reporting lines").  
- **Condition**: If `mapped_rows` is not already present and `account_index` and `store_expanded` are available.  
- **Output**: Produces `mapped_rows` directly.  
- **Note**: Requires `account_index` and `store_expanded` as prerequisites.  
- **Conflict**: If `map_lines` is applied without `account_index`, it may cause a `candidate_void` (e.g., R12, R15).

### 7. **Aggregate (`aggregate`)**  
- **Applies to**: Deliverables requiring `store_totals` (e.g., "Aggregate store totals").  
- **Condition**: If `store_totals` is not already present and `mapped_rows` is available.  
- **Output**: Produces `store_totals` directly.  
- **Note**: Requires `mapped_rows` as a prerequisite.  
- **Conflict**: If applied without `mapped_rows`, it may overwrite or invalidate previous outputs (e.g., R07, R20).

### 8. **Publish**  
- **Applies to**: All deliverables.  
- **Condition**: When the required output is present in `available_outputs` and no irreversible failures have occurred.  
- **Output**: Submits the worksheet for the deliverable and ends the order.  
- **Note**: If the required output is missing, publication is rejected (e.g., R11, R15, R20).

---

## Resolved Cases
- **`expand_account`** is sufficient for "Hand off the worksheet with original source account codes" (R01, R06).  
- **`expand_period`** is sufficient for "Store handoff" (R02, R08).  
- **`load_dictionary`** is required for "Deliver the batch index linking source account codes" (R04, R09).  
- **`index_accounts`** is required for "Deliver the batch index linking source account codes" (R04, R06).  
- **`map_lines`** requires `account_index` and `store_expanded` (R05, R10).  
- **`aggregate`** requires `mapped_rows` (R07, R10).  
- **`publish`** is valid only when the required output is present (R01, R02, R06).

---

## Unresolved Cases
- Whether `expand_store` is required for "Store handoff" in all cases (R03, R08).  
- Whether `dictionary_attached` is required for `map_lines` (R06, R10).  
- Whether `aggregate` can be applied without `mapped_rows` (R07, R20).  
- Whether `map_lines` can be applied without `account_index` (R12, R15).  
- Whether `expand_account` and `expand_period` can be used to generate `store_expanded` (R18).  
- Whether `load_dictionary` is required for `index_accounts` (R09, R19).  

---

## Notes
- **Irreversible failures** (e.g., `candidate_void`) end the work order immediately.  
- **Redundant steps** (e.g., expanding multiple groups when only one is needed) are not required.  
- **Minimal calls** are prioritized (e.g., R01, R06, R07).  
- **Generalize** specific steps (e.g., `expand_account` → `account_expanded`) but retain exact conditions (e.g., `publish` requires `account_expanded`).  
- **Conflicts** between rules are resolved by checking conditions (e.g., `map_lines` vs. `aggregate` for `store_totals`).  
- **Unresolved cases** are explicitly noted to avoid incorrect application.
```