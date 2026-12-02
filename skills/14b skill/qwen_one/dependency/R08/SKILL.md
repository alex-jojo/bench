

### Reusable Skill for Ledger Work Orders

**Rule:**  
To complete a work order, **identify the required output** (e.g., `period_expanded`, `mapped_rows`, `store_totals`) and apply the **minimal sequence of operations** to generate it, respecting dependencies. Publish once the required output is present.

---

#### **Applicability and Dependencies**
1. **Expansion Operations First**  
   - If the required output is an expanded group (`period_expanded`, `account_expanded`, `store_expanded`), directly apply the corresponding `expand_*` tool (e.g., `expand_period` for `period_expanded`).  
   - Example:  
     - *R01*: `required_output = period_expanded` → `expand_period` → `publish`.  
     - *R02*: `required_output = account_expanded` → `expand_account` → `publish`.

2. **Preprocessing for Mapping/Aggregation**  
   - For `mapped_rows` or `store_totals`, **load the dictionary** (`load_dictionary`) first, then expand necessary groups (`expand_account`, `expand_store`), and finally apply `map_lines` or `aggregate`.  
   - Example:  
     - *R05*: `required_output = mapped_rows` → `load_dictionary` → `expand_store` → `map_lines` → `publish`.  
     - *R07*: `required_output = store_totals` → `load_dictionary` → `map_lines` → `aggregate` → `publish`.

3. **Check Starting Stock**  
   - If the required output is already in `starting_stock`, skip redundant steps (e.g., *R04*: `dictionary_attached` is in `starting_stock` → `publish` directly).

4. **Order Independence**  
   - Independent operations (e.g., `expand_period` and `expand_account`) can be reordered if they do not block prerequisites.  
   - Example: *R03* and *R08* both use `expand_period` → `expand_account` → `expand_store` in sequence.

---

#### **Unresolved Alternatives**  
- **Prerequisite Conflicts**: Some trajectories (e.g., *R11*, *R12*) failed due to applying `expand_*` without required prerequisites (e.g., `account_index` or `dictionary_attached`).  
  - **Rule**: Always verify prerequisites (e.g., `index_accounts` or `load_dictionary`) before expansions or mappings.  
- **Redundant Steps**: Trajectories like *R09* and *R19* attempted to `publish` before completing all required outputs, leading to rejection.  
  - **Rule**: Only `publish` when the worksheet meets the `required_output` and all dependencies are resolved.

---

#### **Summary**  
This skill ensures minimal, dependency-aware processing by:  
- Directly targeting the required output.  
- Prioritizing prerequisites (e.g., dictionary loading before mapping).  
- Avoiding redundant operations and ensuring publication only when all conditions are met.  

**Citations**:  
- *R01*, *R02*, *R03*, *R05*, *R07* demonstrate direct expansion/mapping sequences.  
- *R11*, *R12*, *R19* highlight failures from missing prerequisites.