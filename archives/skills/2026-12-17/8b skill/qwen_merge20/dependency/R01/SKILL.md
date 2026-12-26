

# Markdown Skill: **Optimized Processing Workflow for Deliverable Fulfillment**

---

## **Application Procedure**

1. **Initial Inspection**  
   - Use `inspect` to identify `available_outputs` and determine missing prerequisites for the target deliverable.  
   - If the deliverable explicitly requires a grouped output (e.g., `period_expanded`, `store_expanded`, `account_expanded`), proceed to expand the corresponding group.  
   - If the deliverable requires `mapped_rows`, ensure `load_dictionary` and `expand_account` are executed first to generate `source_rows` and `account_expanded`.  

2. **Prerequisite Validation**  
   - **For `dictionary_attached`:** Execute `load_dictionary` if `account_index` is present in `starting_stock`.  
   - **For `mapped_rows`:** Confirm `source_rows` are available via `expand_account` or `expand_store` and `load_dictionary` is attached.  
   - **For `store_totals`:** Ensure `map_lines` is completed to generate `mapped_rows` before calling `aggregate`.  

3. **Conditional Operation Execution**  
   - **Group Expansion:**  
     - If `period_expanded` is required, call `expand_period`.  
     - If `store_expanded` is required, call `expand_store`.  
     - If `account_expanded` is required, call `expand_account`.  
   - **Mapping:**  
     - If `mapped_rows` is required, execute `map_lines` after `load_dictionary` and `expand_account`.  
   - **Aggregation:**  
     - If `store_totals` is required, call `aggregate` after `map_lines`.  

4. **Final Publication**  
   - Use `publish` only if the deliverable is fully satisfied by the current `available_outputs`.  
   - Validate via `inspect` that all required outputs (e.g., `store_totals`, `dictionary_attached`) are present.  

---

## **Conditional Rules**

### **Rule 1: Group Expansion Necessity**  
- **If** the deliverable requires a grouped output (e.g., `period_expanded`, `store_expanded`, `account_expanded`) and it is not in `available_outputs`:  
  - **Do:** Call the corresponding expansion tool (`expand_period`, `expand_store`, or `expand_account`).  
  - **Why:** These outputs are explicitly required by the deliverable and cannot be generated through other tools.  

### **Rule 2: Dictionary Attachment Dependency**  
- **If** the deliverable requires `dictionary_attached` and `account_index` is in `starting_stock`:  
  - **Do:** Execute `load_dictionary`.  
  - **Why:** `load_dictionary` is the sole tool that produces `dictionary_attached`, and it is a prerequisite for `map_lines`.  

### **Rule 3: Mapping Line Prerequisites**  
- **If** `mapped_rows` is required and `source_rows` are not present:  
  - **Do:** Expand `account_expanded` or `store_expanded` to unlock `source_rows`.  
  - **Also:** Ensure `load_dictionary` has been executed to enable `map_lines`.  
  - **Why:** `map_lines` depends on both `source_rows` and `dictionary_attached`.  

### **Rule 4: Aggregation Dependency**  
- **If** `store_totals` is required and `mapped_rows` is not in `available_outputs`:  
  - **Do:** Execute `map_lines` to generate `mapped_rows` before calling `aggregate`.  
  - **Why:** `aggregate` requires `mapped_rows` as input, and its absence voids the candidate.  

### **Rule 5: Publication Validation**  
- **If** the deliverable requires a specific output (e.g., `store_totals`, `dictionary_attached`) and it is not in `available_outputs`:  
  - **Do:** Skip `publish` and re-examine prerequisites.  
  - **Why:** Publishing without required outputs results in `candidate_void`.  

---

## **Distinct Supported Cases**

### **Case 1: Single Group Expansion**  
- **Applicability:** Deliverables requiring only one group expansion (e.g., `period_expanded`).  
- **Action:** Call the corresponding expansion tool directly.  
- **Example:** Trajectory R01 required `expand_period` to generate `period_expanded`.  

### **Case 2: Multi-Group Expansion**  
- **Applicability:** Deliverables requiring multiple groups (e.g., `store_expanded`, `account_expanded`).  
- **Action:** Expand groups in any order, but ensure all prerequisites (e.g., `load_dictionary`) are met.  
- **Note:** Order may affect efficiency but not success.  

### **Case 3: Mapping with Preloaded `account_index`**  
- **Applicability:** Deliverables requiring `mapped_rows` where `account_index` is already in `starting_stock`.  
- **Action:** Skip `index_accounts` and proceed to `load_dictionary` and `map_lines`.  

### **Case 4: Aggregation with `mapped_rows`**  
- **Applicability:** Deliverables requiring `store_totals` after mapping.  
- **Action:** Execute `map_lines` → `aggregate` → `publish`.  
- **Note:** Skipping `map_lines` voids `aggregate`.  

---

## **Unresolved Cases**

### **Uncertainty 1: Redundant Inspections**  
- **Scenario:** Trajectory R01 included an extra `inspect` step.  
- **Status:** Uncertain if this is optimal; minimal calls suggest a direct path (`expand_period` → `publish`).  

### **Uncertainty 2: Multi-Group Dependencies**  
- **Scenario:** Deliverables requiring multiple expansions (e.g., `store_expanded` and `period_expanded`).  
- **Status:** Untested; order of expansion may affect efficiency but not success.  

### **Uncertainty 3: Alternative Prerequisites**  
- **Scenario:** Could `map_lines` succeed without `expand_account` if `source_rows` are preloaded?  
- **Status:** Unresolved; evidence from R05 rules this out but does not confirm all cases.  

### **Uncertainty 4: Tool Order Flexibility**  
- **Scenario:** Could `expand_period` or `expand_store` be substituted for `expand_account` in some contexts?  
- **Status:** Unresolved; evidence does not confirm or deny this.  

---

## **Edge Case Handling**

### **Conflict Resolution**  
- **Conflict:** `index_accounts` vs. `expand_account` for `account_expanded`.  
  - **Resolution:** If `account_expanded` is missing, call `expand_account`. If `account_index` is already present, skip `index_accounts`.  
- **Conflict:** `load_dictionary` vs. `map_lines` without `source_rows`.  
  - **Resolution:** `load_dictionary` is required, but `map_lines` fails without `source_rows`.  

### **Failure Handling**  
- **If** `expand_account` is applied redundantly (already executed), it voids the candidate.  
- **If** `map_lines` is called without `source_rows`, it voids the candidate.  
- **If** `aggregate` is called without `mapped_rows`, it voids the candidate.  

---

## **Final Notes**  
- This skill prioritizes minimal calls and prerequisite validation to avoid voids.  
- Unresolved cases (e.g., multi-group dependencies, alternative tool orders) require further testing.  
- Always verify `available_outputs` via `inspect` before `publish` to ensure deliverable requirements are met.  

--- 

This skill synthesizes all 20 sources into a structured, executable workflow while preserving distinct cases and unresolved ambiguities.