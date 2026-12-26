

# Skill: Efficient Worksheet Processing for Deliverables  

## Application Procedure  
1. **Inspect** the worksheet to determine available outputs and required deliverables.  
2. **Check prerequisites** for the target output:  
   - If `dictionary_attached` is required and missing, use `load_dictionary`.  
   - If `mapped_rows` is required, ensure `dictionary_attached` and `source_rows` are available.  
   - If `store_totals` is required, ensure `mapped_rows` and `store_expanded` are available.  
3. **Expand groups** as needed:  
   - For `period_expanded`, `account_expanded`, or `store_expanded`, apply `expand_period`, `expand_account`, or `expand_store` directly.  
   - If multiple expansions are required, prioritize outermost groups first (e.g., `store_expanded` before nested groups).  
4. **Map lines** if `mapped_rows` is required, after ensuring `dictionary_attached` and `source_rows` are present.  
5. **Aggregate** if `store_totals` is required, after mapping and expanding groups.  
6. **Publish** only when the worksheet contains the required deliverable.  

---

## Conditional Rules  
- **Rule 1: Direct Expansion**  
  - If the required output is `period_expanded`, `account_expanded`, or `store_expanded`, apply the corresponding `expand_*` tool directly.  
  - **Precedence**: These outputs do not require intermediate steps (e.g., `map_lines` or `aggregate`).  
  - **Evidence**: Trajectories R01, R03, R08 confirm direct expansion suffices for these outputs.  

- **Rule 2: Dictionary Attachment**  
  - If `dictionary_attached` is required and not in `available_outputs`, use `load_dictionary` immediately.  
  - **Precedence**: `load_dictionary` must precede `map_lines` or `index_accounts`.  
  - **Evidence**: Trajectories R04, R05, R09 validate this dependency.  

- **Rule 3: Mapping Requirements**  
  - To generate `mapped_rows`, ensure `dictionary_attached` and `source_rows` are available.  
  - If `source_rows` is missing, expand groups (e.g., `expand_store`) to unlock it.  
  - **Precedence**: `map_lines` must follow `load_dictionary` and group expansions.  
  - **Evidence**: Trajectories R05, R06, R10 confirm this sequence.  

- **Rule 4: Aggregation for Totals**  
  - To produce `store_totals`, ensure `mapped_rows` and `store_expanded` are available.  
  - **Precedence**: `aggregate` must follow `map_lines` and group expansions.  
  - **Evidence**: Trajectory R07 validates this workflow.  

- **Rule 5: Avoid Redundant Steps**  
  - Skip `index_accounts` if `account_index` is already in `starting_stock`.  
  - Skip `expand_*` tools if the required output is already present in `available_outputs`.  
  - **Evidence**: Trajectory R14 confirms avoiding redundant indexing prevents candidate voiding.  

---

## Unresolved Cases  
1. **Multiple Group Expansions**:  
   - If the deliverable requires multiple expansions (e.g., `store_expanded` and `period_expanded`), the order of expansion is ambiguous. Trajectory R13 shows that non-outermost expansions void the candidate, but no rule specifies the exact sequence for nested groups.  

2. **Ambiguous Prerequisites**:  
   - For `mapped_rows`, some trajectories (e.g., R05) require `expand_store` before `map_lines`, while others (e.g., R06) do not. The necessity of group expansions depends on whether `source_rows` is preloaded.  

3. **Publication Rejection**:  
   - Trajectory R20 shows publication may fail even after completing steps like `map_lines` and `aggregate`. The exact cause (e.g., missing `mapped_rows`, misaligned outputs) remains unresolved.  

4. **Dictionary Dependency**:  
   - Trajectory R12 suggests `load_dictionary` may be required before expansions, but the tool description does not explicitly state this. The necessity of the dictionary for expansions is untested.  

5. **Missing Prerequisites**:  
   - If `source_rows` is absent, expanding groups (e.g., `expand_store`) may unlock it, but this is only confirmed in R09. Other scenarios (e.g., missing `account_index`) are untested.  

---

## Notes  
- **Single-Instance Scope**: This skill is derived from observed trajectories and cannot guarantee success for all scenarios.  
- **Resource Constraints**: Work unit limits may affect step ordering (e.g., `inspect` is optional but may be required for complex workflows).  
- **Tool Dependencies**: Some steps (e.g., `map_lines`) require unlisted prerequisites (e.g., nested group validity), which may vary by worksheet state.  

This skill balances efficiency with the observed constraints of the instance, prioritizing minimal calls while respecting prerequisite dependencies.