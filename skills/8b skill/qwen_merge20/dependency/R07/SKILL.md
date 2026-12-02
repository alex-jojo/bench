

# Markdown Skill: Work Order Processing Guide

## Application Procedure
1. **Inspect Initial State**: Use `inspect` to identify available outputs, starting_stock, and remaining work units.  
2. **Determine Deliverable**: Identify the target output (e.g., `period_expanded`, `store_totals`, `mapped_rows`).  
3. **Execute Required Tools**: Apply tools in sequence based on the deliverable, ensuring prerequisites are met.  
4. **Publish**: Once the deliverable is met, use `publish` to submit the worksheet.  

---

## Conditional Rules  
### **Deliverable: `period_expanded`**  
- **Action**: `expand_period` → `publish`.  
- **Prerequisites**: None (directly produces `period_expanded`).  
- **Unresolved**: No dependencies on other expansions (e.g., `store_expanded`).  

### **Deliverable: `account_expanded`**  
- **Action**: `expand_account` → `publish`.  
- **Prerequisites**: None (directly produces `account_expanded`).  
- **Unresolved**: No dependencies on other expansions (e.g., `period_expanded`).  

### **Deliverable: `store_expanded`**  
- **Action**: `expand_store` → `publish`.  
- **Prerequisites**: None (directly produces `store_expanded`).  
- **Unresolved**: No dependencies on other expansions (e.g., `account_expanded`).  

### **Deliverable: `account_index`**  
- **Action**:  
  - If `dictionary_attached` is already in `starting_stock`: `index_accounts` → `publish`.  
  - Else: `load_dictionary` → `index_accounts` → `publish`.  
- **Unresolved**: No evidence of dependencies on expansions (e.g., `expand_account`).  

### **Deliverable: `mapped_rows`**  
- **Action**: `index_accounts` → `expand_store` → `map_lines` → `publish`.  
- **Prerequisites**:  
  - `dictionary_attached` must be present.  
  - `source_rows` must be generated via `expand_store`.  
- **Unresolved**: Could `expand_account` or `expand_period` be optional?  

### **Deliverable: `store_totals`**  
- **Action**: `index_accounts` → `map_lines` → `aggregate` → `publish`.  
- **Prerequisites**:  
  - `dictionary_attached` must be present.  
  - `source_rows` must be generated via `expand_store`.  
- **Unresolved**: Could `expand_store` be skipped if `source_rows` is already available?  

### **Deliverable: `dictionary_attached`**  
- **Action**: `load_dictionary` → `publish`.  
- **Prerequisites**: None (directly produces `dictionary_attached`).  
- **Unresolved**: No evidence of dependencies on expansions.  

### **Deliverable: `source_rows`**  
- **Action**: `expand_store` → `publish`.  
- **Prerequisites**: None (directly produces `source_rows`).  
- **Unresolved**: Could `source_rows` be overwritten by subsequent steps (e.g., `map_lines`)?  

---

## Unresolved Cases  
1. **Tool Overlaps**:  
   - Could `expand_account` or `expand_period` be required for `store_expanded` in other contexts?  
   - Is `expand_store` the only way to generate `source_rows`, or are other tools possible?  

2. **Order Conflicts**:  
   - If `expand_store` is executed after `map_lines`, does it void the candidate?  
   - Could `aggregate` be used instead of `map_lines` for `store_totals` in some workflows?  

3. **Prerequisite Ambiguity**:  
   - Is `dictionary_attached` a mandatory prerequisite for `index_accounts`, or could it be optional?  
   - Are `expand_account` or `expand_period` required for `map_lines` in all cases?  

4. **Resource Constraints**:  
   - If work units are insufficient, could steps like `expand_store` or `map_lines` fail silently?  

---

## Notes  
- **Single-Use Tools**: Once a tool is applied (e.g., `expand_store`), its output is consumed and cannot be reused.  
- **Inspection Critical**: Always use `inspect` before critical steps (e.g., `publish`) to verify required outputs.  
- **Failure Handling**: A failed submission (e.g., `candidate_void`) indicates a missing prerequisite, not a tool-specific error.  

This skill is derived from observed trajectories and does not generalize to all scenarios. Adjustments may be required for untested dependencies or alternative workflows.