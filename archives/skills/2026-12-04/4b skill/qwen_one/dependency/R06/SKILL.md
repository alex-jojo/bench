

**Skill: Sequential Expansion and Publication for Required Outputs**  
**Applicability**: Use when the work order requires a specific output (e.g., `account_expanded`, `period_expanded`, `store_expanded`, `store_totals`, etc.) and the starting stock includes the base worksheet.  

**Rules**:  
1. **Inspect First**: Begin with `inspect` to confirm available outputs and operations.  
   - *Example*: Trajectory `R01` used `inspect` to verify `base_worksheet` was available before expanding `account_expanded`.  

2. **Perform Necessary Expansions**:  
   - For **store_expanded** (e.g., `R03`), expand `account`, `period`, and `store` in sequence.  
   - For **period_expanded** (e.g., `R02`), expand `account` first, then `period`.  
   - For **account_index** (e.g., `R04`), ensure `dictionary_attached` is present before using `index_accounts`.  

3. **Chain Dependent Operations**:  
   - For **store_totals** (e.g., `R07`), use `aggregate` after `map_lines`, which requires `index_accounts` and `load_dictionary`.  
   - For **mapped_rows** (e.g., `R05`), map lines after `index_accounts` and `expand_store`.  

4. **Publish Once Ready**:  
   - Publish only after the required output is in `available_outputs`.  
   - *Example*: Trajectory `R03` published after `store_expanded` was generated.  

**Unresolved Cases**:  
- **Order Sensitivity**: Trajectory `R11` failed because `expand_period` was applied without first loading `dictionary_attached`, leading to a void.  
- **Prerequisite Checks**: Trajectory `R15` failed due to missing `source_rows` before attempting `map_lines`.  
- **Overlap in Steps**: Some cases (e.g., `R18`) required `expand_account` and `expand_period` but failed to validate `store_expanded` before publishing.  

**Citations**:  
- Successful sequences: `R01` (expand_account → publish), `R03` (expand_account/period/store → publish), `R07` (index_accounts → map_lines → aggregate → publish).  
- Counterexamples: `R11` (voided `expand_period` due to missing `dictionary_attached`), `R15` (failed `map_lines` without `source_rows`).  

**Key Takeaway**: Always validate prerequisites and sequence operations based on dependencies. Avoid redundant `inspect` steps unless confirming a missing prerequisite.