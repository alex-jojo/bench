

### Skill: **Process and Publish with Required Expansions and Aggregations**

**Supported Rules:**  
1. **Dictionary Prerequisite Check:**  
   - If `dictionary_attached` is not present, load it using `load_dictionary` before any expansions or mappings.  
   - *Unresolved:* Some trajectories (e.g., R02) skip this step if the dictionary is already in `starting_stock`.  

2. **Group Expansion Order:**  
   - Expand **period**, **account**, and **store** groups in sequence if required by the target output.  
   - *Counterexample:* R03 expands `period`, `account`, then `store` for `store_expanded`.  
   - *Unresolved:* Order may vary based on dependencies (e.g., `expand_period` before `expand_account`).  

3. **Indexing Requirement:**  
   - If `account_index` or `mapped_rows` is needed, perform `index_accounts` after loading the dictionary.  
   - *Counterexample:* R04 skips `expand_account` for `account_index`.  

4. **Mapping and Aggregation:**  
   - For `mapped_rows`, run `map_lines` after `index_accounts` and `expand_store`.  
   - For `store_totals`, use `aggregate` after `map_lines`.  
   - *Unresolved:* R07 requires `map_lines` before `aggregate`, but R05 skips `aggregate` for `mapped_rows`.  

5. **Publish When Ready:**  
   - Publish only after all required outputs (e.g., `period_expanded`, `store_totals`) are present.  
   - *Counterexample:* R01 publishes after `expand_period` alone.  

**Applicability:**  
- Works for targets like `period_expanded`, `store_expanded`, `account_index`, `mapped_rows`, or `store_totals`.  
- Requires checking `available_outputs` via `inspect` to avoid redundant steps.  

**Unresolved Cases:**  
- **Order of Expansions:** Some trajectories (e.g., R03) expand multiple groups, while others (e.g., R02) expand only one.  
- **Aggregation vs. Mapping:** `aggregate` is optional for `mapped_rows` (R05), but required for `store_totals` (R07).  

**Example Workflow:**  
1. `inspect` → 2. `load_dictionary` (if missing) → 3. Expand required groups → 4. Index/Map/Aggregate as needed → 5. `publish`.  

This skill balances efficiency and correctness by prioritizing prerequisites and adapting to target-specific dependencies.