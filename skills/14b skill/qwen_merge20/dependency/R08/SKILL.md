

# Skill: Task Execution for Worksheet Processing

## Application Procedure

1. **Identify the Required Deliverable**  
   Determine the target output (e.g., `period_expanded`, `account_expanded`, `store_expanded`, `mapped_rows`, `dictionary_attached`, `store_totals`) from the work order.

2. **Apply Tools in Correct Order**  
   Follow the conditional rules below to select and sequence operations. Ensure all prerequisites are met before applying a tool.

3. **Publish When Ready**  
   Use `publish` only when the worksheet meets the deliverable requirements. Inspect the worksheet to confirm all required outputs are present.

4. **Avoid Redundant or Conflicting Steps**  
   Do not reuse tools that have already been applied (single-use). Skip steps that are not required for the deliverable.

---

## Conditional Rules

### **Deliverable: `period_expanded`**  
- **Action**: Apply `expand_period` directly.  
- **Prerequisites**: `starting_stock` must include the supplier's batch.  
- **Output**: `period_expanded` is added to available outputs.  

### **Deliverable: `account_expanded`**  
- **Action**: Apply `expand_account`.  
- **Prerequisites**:  
  - `account_index` must be present (from `starting_stock` or `index_accounts`).  
  - Ensure the account group is exposed (via inspection or prior expansion).  
- **Output**: `account_expanded` is added to available outputs.  

### **Deliverable: `store_expanded`**  
- **Action**: Apply `expand_store`.  
- **Prerequisites**:  
  - `source_rows` must be available (via `expand_store` or `starting_stock`).  
  - If `account_expanded` is required, ensure `expand_account` is executed first (see R13).  
- **Output**: `store_expanded` is added to available outputs.  

### **Deliverable: `mapped_rows`**  
- **Action**: Apply `map_lines`.  
- **Prerequisites**:  
  - `source_rows` must be present (via `expand_store` or `starting_stock`).  
  - `dictionary_attached` must be present (via `load_dictionary`).  
  - If `account_index` is required, ensure `index_accounts` is executed before `load_dictionary` (R12) or after (R14) — **uncertain**.  
- **Output**: `mapped_rows` is added to available outputs.  

### **Deliverable: `dictionary_attached`**  
- **Action**: Apply `load_dictionary`.  
- **Prerequisites**: None (unless `index_accounts` is required first — see R12 vs. R14).  
- **Output**: `dictionary_attached` is added to available outputs.  

### **Deliverable: `store_totals`**  
- **Action**: Apply `aggregate` after `map_lines` and `expand_store`.  
- **Prerequisites**:  
  - `mapped_rows` must be present (from `map_lines`).  
  - `source_rows` must be available (via `expand_store`).  
- **Output**: `store_totals` is added to available outputs.  

---

## Unresolved Cases

### **Conflicting Dependencies**  
- **Indexing and Dictionary Order**:  
  - R12 claims `index_accounts` must precede `load_dictionary`, while R14 states `load_dictionary` must precede `index_accounts`.  
  - **Uncertainty**: Which order is correct? Both trajectories fail when dependencies are unmet, but the required sequence is unresolved.  

- **Store Expansion Dependency**:  
  - R13 requires `expand_account` before `expand_store`, but R10 and R17 show `expand_store` being used independently.  
  - **Uncertainty**: Is `expand_account` always a prerequisite for `expand_store`?  

### **Untested Possibilities**  
- **Redundant Expansions**: Could `expand_account` or `expand_period` indirectly produce `store_expanded` (R03)?  
- **Alternative Paths for `mapped_rows`**: Could `aggregate` or `inspect` bypass `map_lines` for `mapped_rows` (R05)?  
- **Dictionary Attachment Without Indexing**: Could `load_dictionary` succeed without `index_accounts` (R12 vs. R14)?  

### **Evidence-Ruled-Out Cases**  
- **Publish Without Required Output**: Attempting `publish` without the target deliverable (e.g., `store_expanded` in R18) results in failure.  
- **Map Lines Without Source Rows**: Applying `map_lines` without `source_rows` (R15) voids the candidate.  
- **Expand Store Without Source Rows**: `expand_store` fails if `source_rows` are not available (R17).  

---

## Notes  
- **Single-Use Tools**: Reusing an operation (e.g., `expand_period` twice) voids the candidate.  
- **Resource Constraints**: If work units are exhausted, `publish` has no effect.  
- **Inspect First**: Use `inspect` to verify available outputs and prerequisites before applying tools.  

This skill synthesizes 20 trajectories into a structured, context-dependent workflow. Apply it with caution for untested or conflicting cases.