

# Markdown Skill: Work Order Processing with Conditional Tool Application

## Application Procedure
1. **Identify Target Deliverable**: Determine the required output from the task (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `dictionary_attached`, `mapped_rows`, `store_totals`, `source_rows`).  
2. **Check Starting Stock**: Verify available outputs in `starting_stock` using `inspect`.  
3. **Apply Tools in Order**: Execute tools based on the deliverable and prerequisites.  
4. **Publish When Ready**: Use `publish` only when the deliverable is fully satisfied and no prerequisites are missing.  
5. **Handle Failures**: If a tool fails, re-evaluate dependencies and avoid reapplying tools already performed by the supplier or during this order.  

---

## Conditional Rules

### **1. Direct Expansion for Single Group Output**  
- **If target is `period_expanded`**:  
  - Apply `expand_period`.  
  - Publish immediately.  
  - *Unresolved*: If multiple grouping keys (e.g., `period` and `store`) are required, additional expansions may be needed.  

- **If target is `account_expanded`**:  
  - Check `inspect` for `account_index` (must exist).  
  - Apply `expand_account`.  
  - Publish immediately.  
  - *Unresolved*: If `account_index` is missing, this step fails.  

- **If target is `store_expanded`**:  
  - Apply `expand_store`.  
  - Publish immediately.  
  - *Unresolved*: Expanding other groups (e.g., `account`, `period`) may be optional or context-dependent.  

---

### **2. Dictionary Attachment**  
- **If target is `dictionary_attached`**:  
  - Apply `load_dictionary` immediately.  
  - Publish.  
  - *Unresolved*: If `dictionary_attached` is already in `starting_stock`, this step is redundant.  

---

### **3. Mapping Lines for `mapped_rows`**  
- **If target is `mapped_rows`**:  
  1. Ensure `source_rows` is available:  
     - Expand `account` and `store` groups (if not already present).  
  2. Apply `map_lines` after `load_dictionary` (if required).  
  3. Publish.  
  - *Unresolved*: If `source_rows` is missing, `map_lines` fails irreversibly.  

---

### **4. Aggregation for `store_totals`**  
- **If target is `store_totals`**:  
  1. Ensure `mapped_rows` is available (via `map_lines` and `load_dictionary`).  
  2. Apply `aggregate`.  
  3. Publish.  
  - *Unresolved*: Aggregation may require additional grouping keys (e.g., `period` or `account`).  

---

### **5. Source Rows Availability**  
- **If target is `source_rows`**:  
  - Expand `account`, `period`, and `store` groups in sequence.  
  - Publish immediately.  
  - *Unresolved*: If `source_rows` is not generated, additional steps like `map_lines` may be required.  

---

### **6. Index Accounts for `account_index`**  
- **If target is `account_index`**:  
  1. Expand `store` group to generate `source_rows`.  
  2. Apply `index_accounts`.  
  3. Publish.  
  - *Unresolved*: If `source_rows` is missing, `index_accounts` fails irreversibly.  

---

### **7. Precedence Rules**  
- **`load_dictionary` must precede `map_lines`**:  
  - Failure to attach the dictionary voids the candidate.  
- **`expand_account` requires `account_index` and `dictionary_attached`**:  
  - Missing prerequisites void the candidate.  
- **`map_lines` requires `source_rows`**:  
  - Missing `source_rows` voids the candidate.  

---

## Unresolved Cases  
1. **Multiple Grouping Keys**: If `period_expanded` and `store_expanded` are required, does `expand_period` alone suffice, or is `expand_store` mandatory?  
2. **Prerequisite Conflicts**: Could `expand_store` require `account_expanded` or `period_expanded` as prerequisites?  
3. **Irreversible Failures**: If `expand_account` fails, is the entire workflow voided, or can partial progress be salvaged?  
4. **Tool Redundancy**: Can `map_lines` or `aggregate` replace `index_accounts` in certain contexts?  

---

## Notes  
- **Tool Reapplication**: Applying a tool already performed by the supplier or during this order voids the candidate.  
- **Optimal Calls**: Prioritize direct paths (e.g., `expand_store` for `store_expanded`) to minimize calls.  
- **Failure Handling**: A failed submission invalidates only the observed case; re-evaluate dependencies for new tasks.  

--- 

This skill synthesizes all 20 sources into a structured decision tree, preserving distinct cases, dependencies, and unresolved conflicts.