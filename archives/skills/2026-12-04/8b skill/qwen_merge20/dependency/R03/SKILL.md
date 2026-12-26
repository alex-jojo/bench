

# Markdown Skill: **Optimized Work Order Execution with Conditional Processing**

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to verify `available_outputs`, `starting_stock`, and remaining work units.  
2. **Determine Deliverable**: Identify the required output (e.g., `store_expanded`, `mapped_rows`, `store_totals`).  
3. **Check Prerequisites**: Confirm if required outputs (e.g., `dictionary_attached`, `account_index`, `period_expanded`) are already present.  
4. **Execute Required Tools**:  
   - **Direct Expansion**: If deliverable is an expanded group (e.g., `store_expanded`, `period_expanded`), apply `expand_*` directly.  
   - **Mapping Workflow**: For `mapped_rows`, execute `load_dictionary → index_accounts → expand_period → map_lines`.  
   - **Aggregation**: For `store_totals`, use `index_accounts → map_lines → aggregate`.  
   - **Dictionary Handoff**: If `dictionary_attached` is missing, apply `load_dictionary`.  
5. **Publish**: Once the deliverable is achieved, use `publish`.  

---

## Conditional Rules

### **Rule 1: Direct Expansion for Expanded Groups**  
- **If**: Deliverable is `store_expanded`, `period_expanded`, or `account_expanded` and no other outputs are required.  
- **Then**: Apply `expand_store`, `expand_period`, or `expand_account` directly.  
- **Exception**: If `available_outputs` already contain the required group, skip expansion.  

### **Rule 2: Mapping Requires Indexing and Period Expansion**  
- **If**: Deliverable is `mapped_rows` and `account_index`/`period_expanded` are missing:  
  - Execute `load_dictionary` (if `dictionary_attached` is absent).  
  - Apply `index_accounts` → `expand_period` → `map_lines`.  
- **Exception**: If `account_expanded`/`store_expanded` are already present, skip expansions.  

### **Rule 3: Aggregation for Store Totals**  
- **If**: Deliverable is `store_totals` and `mapped_rows` is missing:  
  - Execute `index_accounts` → `map_lines` → `aggregate`.  
- **Exception**: If `store_expanded` is present, skip `map_lines` (but `index_accounts` is still required).  

### **Rule 4: Dictionary Attachment**  
- **If**: `dictionary_attached` is not in `available_outputs`:  
  - Apply `load_dictionary`.  
- **Exception**: If `load_dictionary` is redundant (e.g., already attached), skip to publish.  

### **Rule 5: Avoid Redundant Operations**  
- **If**: Supplier’s batch is present in `starting_stock` and the required output is already available:  
  - Skip processing and `publish` directly.  
- **Exception**: If the required output is missing, apply the necessary tool (e.g., `index_accounts` for `account_index`).  

---

## Unresolved Cases

### **Case 1: Conflicting Prerequisites**  
- **Conflict**: `expand_period` may require `expand_account` (per R13) or not (per R03).  
- **Resolution**: Apply `expand_account` before `expand_period` to avoid voiding the candidate.  

### **Case 2: Source Rows Dependency**  
- **Conflict**: `map_lines` requires `source_rows` (R15), but no tool explicitly generates it.  
- **Resolution**: Assume `source_rows` is derived from prior expansions (e.g., `expand_store`, `expand_account`).  

### **Case 3: Tool Redundancy**  
- **Conflict**: `index_accounts` may void the candidate if the supplier’s batch already includes `account_index` (R12).  
- **Resolution**: Inspect `available_outputs` before applying `index_accounts`.  

### **Case 4: Order Flexibility**  
- **Conflict**: Some workflows suggest `expand_store` → `expand_account` → `expand_period` (R08), while others prioritize `expand_account` first (R05).  
- **Resolution**: Prioritize `expand_account` before `expand_period` to avoid voids.  

---

## Notes  
- **Single-Use Constraint**: Reapplying a tool (e.g., `load_dictionary`) after its output is present voids the candidate.  
- **Work Unit Efficiency**: Minimize calls by skipping redundant steps (e.g., `expand_account` if `account_expanded` is already available).  
- **Publication Validity**: Only publish when the worksheet contains the exact required deliverable (e.g., `mapped_rows`, `store_totals`).  

--- 

This skill synthesizes all 20 sources into a structured, executable framework, prioritizing clarity, efficiency, and adherence to the task rules. Uncertainties are explicitly noted, ensuring the agent can handle ambiguous cases while following validated procedures.