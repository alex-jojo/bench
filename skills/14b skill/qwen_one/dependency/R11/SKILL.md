

### Reusable Skill: **Targeted Expansion and Publication Workflow**

**Rules and Applicability**  
1. **Identify Required Output**: Determine the deliverable (e.g., `account_expanded`, `store_totals`, `mapped_rows`) from the work order's `required_output`.  
2. **Prerequisite-Driven Tool Selection**:  
   - **Expand Operations**: Use `expand_account`, `expand_store`, or `expand_period` to generate group keys (e.g., `account_expanded`) if they are explicitly required.  
   - **Indexing and Mapping**: Use `index_accounts` (requires `dictionary_attached`) and `map_lines` (requires `account_index` and `dictionary_attached`) for reporting-line assignments.  
   - **Aggregation**: Use `aggregate` only after `map_lines` to produce `store_totals`.  
3. **Reuse Existing Outputs**: Skip steps if outputs like `dictionary_attached` or `account_expanded` are already in `starting_stock`.  
4. **Publish When Ready**: Submit via `publish` only when all required outputs (e.g., `source_rows`, `store_totals`) are present in `available_outputs`.  

**Unresolved Alternatives**  
- **Order Flexibility**: Independent operations (e.g., `expand_account` and `expand_store`) may be reordered, but dependencies (e.g., `index_accounts` → `map_lines`) must be respected.  
- **Dictionary Attachment**: If `dictionary_attached` is missing, `load_dictionary` must be called before `index_accounts` or `map_lines`.  

**Examples**  
- **Account Handoff (R01)**: `expand_account` → `publish` (no prerequisites needed for `account_expanded`).  
- **Store Close Schedule (R07)**: `index_accounts` → `map_lines` → `aggregate` → `publish` (prerequisites: `dictionary_attached` already present).  
- **Failed Case (R11)**: Attempted `expand_store` without `dictionary_attached`, leading to void.  

**Counterexample Checks**  
- **Invalid Prerequisites**: Trajectories like R12 (failed `index_accounts` without `dictionary_attached`) and R13 (failed `expand_period` without `period_expanded` dependencies) confirm the need for prerequisite validation.  
- **Redundant Steps**: Trajectories like R03 (expanded `account`, `store`, `period` sequentially) show that expansions can be ordered independently but must align with the required output.  

**Efficiency Note**: Minimize calls by reusing `starting_stock` and avoiding redundant expansions (e.g., R02 reused `dictionary_attached` from `starting_stock`).