

# Markdown Skill: Work Order Completion via Conditional Processing

## Application Procedure
1. **Identify the required deliverable** (e.g., `store_expanded`, `mapped_rows`, `dictionary_attached`).  
2. **Check prerequisites** for the target output using `inspect` to verify available outputs.  
3. **Apply the appropriate tool** based on the deliverable and prerequisites, ensuring no redundant operations.  
4. **Publish** only when the deliverable is fully met (e.g., `store_expanded`, `mapped_rows`, etc.).  
5. **Handle failures** by re-evaluating prerequisites and adjusting the sequence of operations.  

---

## Conditional Rules
### 1. **Direct Group Expansion for Deliverables**  
- **If** the required output is `store_expanded`, `account_expanded`, or `period_expanded`:  
  - Apply `expand_store`, `expand_account`, or `expand_period` directly.  
  - **Publish** immediately if no further processing is needed (e.g., `store_expanded` alone suffices for "Store handoff").  
  - **Exception**: If nested expansions (e.g., `store → period`) are required, apply outermost groups first.  

### 2. **Dictionary-Dependent Operations**  
- **If** `load_dictionary` is required:  
  - Apply `load_dictionary` **before** `expand_account`, `expand_period`, or `map_lines`.  
  - **Failure to load** the dictionary voids the candidate (e.g., trajectory R19).  
- **If** `map_lines` is needed:  
  - Ensure `dictionary_attached` and `source_rows` are available.  
  - Expand `period` or `store` to unlock `source_rows` if missing (e.g., R05, R10).  

### 3. **Mapping Workflow**  
- **If** the deliverable is `mapped_rows`:  
  - Apply `index_accounts` → `load_dictionary` → `expand_period` → `map_lines`.  
  - **Avoid** reapplying tools to preexisting outputs (e.g., `index_accounts` on existing `account_index` voids the candidate).  
  - **Failure**: If `source_rows` or `dictionary_attached` is missing, the workflow fails (e.g., R15, R16).  

### 4. **Aggregation for Totals**  
- **If** the deliverable is `store_totals`:  
  - Apply `load_dictionary` → `map_lines` → `aggregate` → `publish`.  
  - **Prerequisite**: `source_rows` and `mapped_rows` must be available before `aggregate`.  

### 5. **Avoid Redundant Operations**  
- **If** an output (e.g., `account_index`, `period_expanded`) is already in `starting_stock` or `available_outputs`:  
  - Reapplying the tool (e.g., `index_accounts` again) voids the candidate (e.g., R14).  
  - Skip redundant steps to minimize calls.  

### 6. **Period Expansion Before Publication**  
- **If** `period_expanded` is required:  
  - Apply `expand_period` **before** `publish` (e.g., R03, R18).  
  - **Failure**: Missing `period_expanded` leads to publication rejection (e.g., R18).  

---

## Unresolved Cases
1. **Dependency Chains**:  
   - Is `store_expanded` a prerequisite for `account_expanded` (e.g., R02)?  
   - Can `expand_period` be applied independently without prior expansions (e.g., R03)?  

2. **Tool Order Variability**:  
   - Are alternative expansion orders (e.g., `account → period → store`) valid for unlocking `source_rows` (e.g., R08)?  
   - Can `aggregate` be applied after `map_lines` without voiding the candidate (e.g., R17)?  

3. **Prerequisite Ambiguity**:  
   - What exact prerequisites are required for `expand_account` (e.g., R11)?  
   - Could missing `store_expanded` or `account_expanded` cause `map_lines` to fail (e.g., R16)?  

4. **Redundancy vs. Necessity**:  
   - Is `load_dictionary` always required for `map_lines` (e.g., R16), or can it be skipped if the dictionary is pre-attached (e.g., R19)?  
   - Can `source_rows` alone suffice for publication (e.g., R20), or are additional steps (e.g., `map_lines`) mandatory?  

---

## Notes
- **Generalization Limitations**: Rules are context-specific to the observed trajectories (e.g., "Store handoff" vs. "Reporting-line detail").  
- **Failure Handling**: A failed submission rules out the outcome for the observed case but does not invalidate other workflows.  
- **Tool Constraints**: Operations are single-use; reapplying them voids the candidate (e.g., R14).  

This skill synthesizes all 20 sources into a structured, executable guide while preserving distinct cases, dependencies, and unresolved ambiguities.