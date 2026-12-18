

# Skill: Comprehensive Work Order Processing for Deliverables

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify available outputs and remaining resources.  
2. **Determine Target Deliverable**: Check if the required output is already available in `starting_stock` or `available_outputs`.  
3. **Apply Conditional Rules**: Execute steps based on the required deliverable (e.g., `store_expanded`, `mapped_rows`, `store_totals`).  
4. **Handle Dependencies**: Ensure prerequisites (e.g., `dictionary_attached`, `account_expanded`) are met before applying dependent tools.  
5. **Publish**: Submit the worksheet once all required outputs are present and validated.  

---

## Conditional Rules

### **1. Direct Expansion for Group Keys**
- **Rule**: If the required output is `store_expanded`, `period_expanded`, or `account_expanded`, apply `expand_store`, `expand_period`, or `expand_account` directly.  
  - **Applicability**: Valid when no other grouping or mapping operations are needed (e.g., `store_expanded` for "store-level data").  
  - **Unresolved**: Does not account for scenarios requiring intermediate steps (e.g., `load_dictionary` for `mapped_rows`).  

### **2. Dictionary Attachment for Mapping**
- **Rule**: If `dictionary_attached` is required, execute `load_dictionary` before `map_lines`.  
  - **Applicability**: Mandatory for `mapped_rows` or `store_totals` (e.g., R05, R06).  
  - **Failure Case**: Skipping `load_dictionary` voids the candidate (R13, R16).  

### **3. Mapping Line Assignment**
- **Rule**: To produce `mapped_rows`, follow this sequence:  
  1. `load_dictionary` → 2. `expand_account` → 3. `map_lines`.  
  - **Applicability**: Required when `source_rows` are not pre-supplied (R10, R15).  
  - **Failure Case**: Missing `source_rows` or unexpanded groups invalidates `map_lines` (R15).  

### **4. Aggregation for Totals**
- **Rule**: To produce `store_totals`, apply:  
  1. `load_dictionary` → 2. `map_lines` → 3. `aggregate`.  
  - **Applicability**: Valid when the deliverable explicitly requires summarized data (R07, R20).  
  - **Failure Case**: Skipping `map_lines` or `load_dictionary` voids the candidate (R17).  

### **5. Avoid Reapplying Single-Use Tools**
- **Rule**: Skip `index_accounts` or `expand_*` if the output is already present in `starting_stock` or `available_outputs` (R14).  
  - **Applicability**: Prevents irreversible failures (e.g., reapplying `index_accounts` when `account_index` exists).  

### **6. Publication Conditions**
- **Rule**: Publish only when the worksheet matches the required deliverable (e.g., `store_expanded`, `mapped_rows`).  
  - **Applicability**: Valid if all prerequisites are met (e.g., `dictionary_attached` for `mapped_rows`).  
  - **Failure Case**: Publishing without required outputs (e.g., missing `source_rows` in R15) results in rejection.  

---

## Unresolved Cases

### **1. Conflicting Prerequisites**
- **Case**: If `map_lines` fails, the cause could be missing `dictionary_attached` (R16) or unexpanded groups (R15).  
- **Uncertainty**: Cannot definitively distinguish between these root causes without additional evidence.  

### **2. Order of Expansions**
- **Case**: Expanding `store` before `period` may invalidate `source_rows` (R08).  
- **Uncertainty**: The correct sequence depends on the deliverable (e.g., `source_rows` vs. `mapped_rows`).  

### **3. Single-Use Tool Conflicts**
- **Case**: Applying `expand_account` after `account_expanded` is already present voids the candidate (R14).  
- **Uncertainty**: No evidence confirms whether this applies universally or contextually.  

### **4. Ambiguous Deliverables**
- **Case**: If the target is "original postings" (e.g., `source_rows`), expansions may be unnecessary (R08).  
- **Uncertainty**: The required output could vary between `source_rows` and `mapped_rows` based on the task.  

---

## Resolved Dependencies

| Deliverable        | Required Tools                          | Notes                              |
|--------------------|-----------------------------------------|------------------------------------|
| `store_expanded`   | `expand_store`                          | Directly produces the output.      |
| `period_expanded`  | `expand_period`                         | No other expansions are required.  |
| `account_expanded` | `expand_account`                        | Mandatory for `mapped_rows`.       |
| `mapped_rows`      | `load_dictionary`, `expand_account`, `map_lines` | Prerequisites must be met.         |
| `store_totals`     | `load_dictionary`, `map_lines`, `aggregate` | Aggregation depends on mapping.    |
| `dictionary_attached` | `load_dictionary`                   | Required for mapping and publication. |

---

## Notes
- **Single-Use Constraints**: Reapplying tools (e.g., `index_accounts`) voids the candidate.  
- **Resource Efficiency**: Prioritize steps that avoid redundant operations (e.g., skip `expand_store` if not needed).  
- **Publication Validity**: Always confirm the worksheet matches the required deliverable before submitting.  

This skill synthesizes all observed cases, resolving conflicts where possible and retaining unresolved dependencies for further validation.