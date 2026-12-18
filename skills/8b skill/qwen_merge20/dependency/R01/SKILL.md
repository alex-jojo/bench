

# **Skill: Completing Work Orders via Structured Processing and Validation**

## **Application Procedure**
1. **Verify Required Outputs**: Use `inspect` to check `available_outputs` against the deliverable requirements. If any required outputs (e.g., `store_expanded`, `dictionary_attached`, `mapped_rows`) are missing, execute the necessary tools to generate them.
2. **Expand Groups When Needed**: 
   - If `period_expanded`, `store_expanded`, or `account_expanded` is required, apply `expand_period`, `expand_store`, or `expand_account` respectively. These steps unlock source rows (`source_rows`) or groupings needed for subsequent operations.
   - **Order Matters**: Expand groups in the sequence required by dependencies (e.g., `expand_account` before `map_lines`).
3. **Load Dictionary Before Mapping**: Execute `load_dictionary` to attach the account dictionary, ensuring mapping tools like `map_lines` can reference account definitions.
4. **Map Lines When Needed**: If `mapped_rows` is required, apply `map_lines` after `load_dictionary` and `expand_account` (or other group expansions that generate `source_rows`).
5. **Aggregate When Required**: If `store_totals` or other aggregated outputs are needed, use `aggregate` after `map_lines` and group expansions.
6. **Publish Only When Ready**: Confirm all deliverable outputs are in `available_outputs` via `inspect` before calling `publish`. Avoid premature publication without required outputs.

---

## **Conditional Rules**
### **1. Expansion Necessity**
- **If** the deliverable requires `period_expanded`, `store_expanded`, or `account_expanded` and these are not in `available_outputs`, apply `expand_period`, `expand_store`, or `expand_account` respectively.  
  - **Exception**: If the starting_stock already contains the required expanded group (e.g., `store_expanded`), skip expansion.  
  - **Precedence**: Group expansions must occur before mapping (`map_lines`) or aggregation (`aggregate`).  

### **2. Dictionary Attachment**
- **If** `dictionary_attached` is required and not in `available_outputs`, execute `load_dictionary`.  
  - **Failure**: If `load_dictionary` fails, the candidate is void. Verify prerequisites like `account_index` or `source_rows` are available.  
  - **Exception**: If `dictionary_attached` is already in `starting_stock`, skip this step.  

### **3. Mapping Dependency**
- **If** `mapped_rows` is required, ensure:  
  - `load_dictionary` has been executed (to attach the dictionary).  
  - `source_rows` are available (via `expand_account`, `expand_store`, or `expand_period`).  
  - `map_lines` is applied after these prerequisites.  
  - **Failure**: If `map_lines` fails, check if `account_index` or `source_rows` are missing.  

### **4. Aggregation Requirement**
- **If** `store_totals` is the deliverable, apply `aggregate` after `map_lines` and all relevant group expansions (e.g., `period_expanded`, `store_expanded`).  
  - **Failure**: Aggregation without `mapped_rows` voids the candidate.  

### **5. Publication Validation**
- **Only publish** if all required outputs (e.g., `store_totals`, `mapped_rows`, `dictionary_attached`) are in `available_outputs`.  
  - **Exception**: If the deliverable explicitly requires a single output (e.g., `period_expanded`), confirm it is available before publishing.  

### **6. Redundant Tool Use**
- **Avoid reapplying** tools (e.g., `index_accounts`, `expand_account`) if their outputs are already in `available_outputs` or `starting_stock`.  
  - **Failure**: Reapplying a tool voids the candidate.  

---

## **Unresolved Cases**
1. **Group Expansion Order**: If multiple groups (e.g., `store_expanded`, `account_expanded`) are required, the order of expansion may affect efficiency. No definitive rule exists for optimal sequencing.  
2. **Alternative Prerequisites**: Could `map_lines` succeed without `expand_account` if `source_rows` are preloaded? Evidence from R05 and R15 suggests this is not guaranteed.  
3. **Dictionary Attachment Alternatives**: If `dictionary_attached` is missing, could it be generated via `index_accounts` or other tools? No confirmed pathway exists.  
4. **Aggregation Without Mapping**: Is `aggregate` valid without `mapped_rows` in certain cases? R17 confirms this leads to failure.  
5. **Missing Source Rows**: If `source_rows` are absent, can `map_lines` or `aggregate` proceed? R15 and R16 show this voids the candidate.  

---

## **Key Notes**
- **Prerequisite Checks**: Always verify that outputs like `account_index`, `source_rows`, or `dictionary_attached` are available before applying dependent tools.  
- **Minimize Calls**: Use `inspect` to validate outputs before proceeding, avoiding unnecessary steps (e.g., R01’s extra `inspect`).  
- **Tool-Specific Constraints**: Some tools (e.g., `load_dictionary`) are irreversible; their failure voids the candidate.  
- **Deliverable Alignment**: Ensure the final output (e.g., `store_totals`, `mapped_rows`) matches the deliverable’s explicit requirements.  

This skill synthesizes all observed rules, prioritizes dependency resolution, and highlights unresolved ambiguities where further testing is needed.