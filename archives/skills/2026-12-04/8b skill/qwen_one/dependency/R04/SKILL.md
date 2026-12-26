

### Reusable Skill: **Target-Driven Workflow Optimization**

**Rules and Applicability:**
1. **Group Expansion (store_expanded, account_expanded, period_expanded):**  
   - **Rule:** Expand the required group **only after** prerequisite operations (e.g., `index_accounts` for `account_expanded`, `expand_store` for `period_expanded`).  
   - **Unresolved Case:** If the group is nested (e.g., `period_expanded` requires `store_expanded` and `account_expanded` first), prioritize outermost expansions first.  
   - **Example:** Trajectory `R03` (period_expanded) expands `store`, then `account`, then `period`.  

2. **Dictionary Attachment (dictionary_attached):**  
   - **Rule:** Use `load_dictionary` **immediately** if the target requires it.  
   - **Counterexample:** Trajectory `R12` failed because `load_dictionary` was attempted after unnecessary expansions.  

3. **Reporting Lines (mapped_rows):**  
   - **Rule:** Load the dictionary **before** `map_lines`.  
   - **Dependency Check:** Ensure `source_rows` or `account_index` exists.  
   - **Example:** Trajectory `R05` (mapped_rows) loads the dictionary, expands `period`, then maps lines.  

4. **Totals (store_totals):**  
   - **Rule:** Aggregate **after** mapping lines and dictionary load.  
   - **Unresolved Case:** Trajectory `R07` (store_totals) required `map_lines` and `load_dictionary` first.  

5. **Publication:**  
   - **Rule:** Publish **only** when all required outputs are present (e.g., `store_expanded` for `R01`, `mapped_rows` for `R05`).  
   - **Counterexample:** Trajectory `R18` failed because `period_expanded` was incomplete.  

**Unresolved Alternatives:**  
- **Order of Expansions:** Some cases (e.g., `R02` vs. `R03`) show conflicting expansion orders. Prioritize outermost groups first.  
- **Prerequisite Checks:** Failing to validate prerequisites (e.g., `index_accounts` for `account_expanded`) leads to errors (e.g., `R11`).  

**Skill Summary:**  
This skill optimizes workflows by mapping required outputs to sequential tool calls, ensuring dependencies are met. It prioritizes group expansions, dictionary loading, and aggregation based on the target, while avoiding redundant steps. Trajectories with missing prerequisites or incorrect orders (e.g., `R11`, `R12`) highlight the need for strict dependency checks.