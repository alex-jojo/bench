

# **Markdown Skill: Task Execution Workflow for Worksheet Deliverables**

---

## **Application Procedure**

1. **Identify the Required Deliverable**  
   Determine the target output (e.g., `period_expanded`, `store_expanded`, `account_expanded`, `mapped_rows`, `store_totals`, `dictionary_attached`, etc.) from the work order.

2. **Check Available Outputs and Prerequisites**  
   Use `inspect` to verify:  
   - Which outputs are already present (`available_outputs`).  
   - Whether required prerequisites (e.g., `dictionary_attached`, `account_index`, `source_rows`) are available.  
   - Remaining work units and call limits.  

3. **Apply Tools in Correct Order**  
   Follow the sequence below, ensuring no prior operations void the candidate:  

   | Deliverable         | Required Steps                                                                 | Notes                                                                 |
   |---------------------|----------------------------------------------------------------------------------|-----------------------------------------------------------------------|
   | `period_expanded`   | Apply `expand_period` directly.                                                | No other steps required.                                              |
   | `store_expanded`    | Apply `expand_store` (ensure no prior `expand_store` exists).                 | Avoid redundant expansions like `expand_period`.                      |
   | `account_expanded`  | Apply `expand_account` (ensure `account_index` is present).                   | If missing, use `index_accounts` (requires `dictionary_attached`).   |
   | `mapped_rows`       | `load_dictionary` → `index_accounts` → `expand_account` → `map_lines`.       | `source_rows` must be available (via `expand_account`).              |
   | `store_totals`      | `index_accounts` → `map_lines` → `aggregate`.                                 | Requires `dictionary_attached` and `source_rows`.                    |
   | `dictionary_attached` | `expand_account` → `load_dictionary`.                                       | `expand_account` exposes data required for dictionary attachment.    |
   | `account_index`     | `expand_account` → `index_accounts`.                                          | `dictionary_attached` must be present.                                |

4. **Publish When Deliverable is Met**  
   Use `publish` once the target output is in `available_outputs`. This ends the order.

5. **Optimize Calls**  
   Reuse existing outputs (e.g., `period_expanded` or `dictionary_attached`). Avoid redundant expansions or mapping if the deliverable does not require them.

---

## **Conditional Rules**

### **Prerequisites for Tools**
- **`index_accounts`**: Requires `dictionary_attached` (produced by `load_dictionary`).  
- **`map_lines`**: Requires `source_rows` (produced by `expand_account`) and `account_index` (produced by `index_accounts`).  
- **`aggregate`**: Requires `mapped_rows` (produced by `map_lines`).  
- **`expand_store`**: Must not have been previously applied (avoids voiding the candidate).  
- **`expand_account`**: Requires `account_index` (unless `source_rows` are already available).  

### **Order of Operations**
- **`load_dictionary`** must precede `index_accounts` and `map_lines`.  
- **`expand_account`** must precede `map_lines` and `index_accounts` (if `source_rows` are not already present).  
- **`aggregate`** must be called after `map_lines` (to avoid voiding the candidate).  

### **Critical Failures**
- **Mapping `source_rows` to `mapped_rows`** voids `source_rows` (use only when deliverable is `mapped_rows`).  
- **Calling `expand_store` without `source_rows` or `mapped_rows`** voids the candidate.  
- **Calling `index_accounts` without `dictionary_attached`** voids the candidate.  

---

## **Unresolved Cases**

1. **Alternative Paths for Deliverables**  
   - Could `expand_period` or `expand_store` be skipped for `store_expanded` or `account_expanded`?  
   - Is `load_dictionary` required for `expand_account` in all cases (e.g., if `dictionary_attached` is already present)?  

2. **Dependency Conflicts**  
   - Does `map_lines` require `account_expanded` or only `source_rows` and `account_index`?  
   - Can `aggregate` be skipped for deliverables targeting `mapped_rows` (instead of `store_totals`)?

3. **Tool Reordering**  
   - Could `index_accounts` precede `expand_account` if `source_rows` are already available?  
   - Does `load_dictionary` require all group expansions (`expand_account`, `expand_store`, `expand_period`) before it can succeed?

4. **Resource Constraints**  
   - How do work unit limits affect the choice between `map_lines` and `aggregate`?  
   - Is `inspect` necessary before each irreversible operation, or can it be optimized?

---

## **Examples of Application**

### **Example 1: Deliverable `store_expanded`**
- **Steps**:  
  1. `inspect` → Confirm no prior `expand_store`.  
  2. Apply `expand_store`.  
  3. `publish` → `store_expanded` is now available.  

### **Example 2: Deliverable `mapped_rows`**
- **Steps**:  
  1. `load_dictionary` → Attach dictionary.  
  2. `index_accounts` → Build account index.  
  3. `expand_account` → Expose `source_rows`.  
  4. `map_lines` → Generate `mapped_rows`.  
  5. `publish` → Deliverable met.  

### **Example 3: Deliverable `store_totals`**
- **Steps**:  
  1. `load_dictionary` → Attach dictionary.  
  2. `index_accounts` → Build account index.  
  3. `expand_account` → Expose `source_rows`.  
  4. `map_lines` → Generate `mapped_rows`.  
  5. `aggregate` → Compute `store_totals`.  
  6. `publish` → Deliverable met.  

---

## **Notes**
- Always prioritize reusing existing outputs (e.g., `dictionary_attached`, `period_expanded`) to minimize calls.  
- Failed submissions (e.g., `candidate_void`) indicate missing prerequisites for the observed case only.  
- This skill is context-dependent and assumes the worksheet starts with `base_worksheet` and `supplier's batch` as per common instructions.