

**Skill: Expand Required Groups and Publish**  
**Applicable Rules:**  
1. **Direct Expansion:** If the required output is an expanded group (e.g., `store_expanded`, `account_expanded`, `period_expanded`), apply the corresponding `expand_*` tool and publish.  
   - Example: For `store_expanded`, use `expand_store` and publish.  
   - **Counterexample:** If the required output is `account_expanded`, expanding `store` first (as in R02) is valid, but expanding `account` directly (e.g., R04) is also valid if prerequisites are met.  

2. **Index/Aggregate:** For outputs like `account_index` or `store_totals`, apply the `index_accounts` or `aggregate` tool, respectively, and publish.  
   - Example: For `account_index`, use `index_accounts` and publish.  

3. **Mapping/Aggregation Chains:** For outputs like `mapped_rows` or `store_totals`, follow the sequence:  
   - `index_accounts` → `expand_period` (or other required expansions) → `map_lines` (or `aggregate`).  
   - Example: For `mapped_rows`, use `index_accounts`, `expand_period`, then `map_lines`, then publish.  

4. **Prerequisite Checks:** Ensure tools like `load_dictionary` are applied if the starting stock lacks the required data (e.g., R09, R14).  

**Unresolved Cases:**  
- **Order of Expansions:** When multiple expansions are needed (e.g., `store`, `account`, `period`), the order may vary depending on dependencies. For example, R03 and R08 both expand `store`, `account`, and `period`, but R02 expands `store` first before `account`.  
- **Failed Tool Applications:** If a tool (e.g., `expand_account` in R11) fails due to missing prerequisites (e.g., `dictionary_attached` not loaded), the order of steps must be adjusted.  

**Example Trajectories:**  
- **R01:** `expand_store` → `publish` (direct expansion).  
- **R05:** `index_accounts` → `expand_period` → `map_lines` → `publish` (mapping chain).  
- **R07:** `index_accounts` → `map_lines` → `aggregate` → `publish` (aggregate chain).  

**Final Action:** Always publish once the required output is available, ensuring all prerequisites are met and no conflicting operations are applied.