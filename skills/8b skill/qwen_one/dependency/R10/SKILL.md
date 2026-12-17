

### Reusable Skill: **Materialize Group Keys and Index Accounts for Reporting**

#### **Supported Rules**  
1. **Inspect Initial State**:  
   - Begin with `inspect` to confirm available outputs and required actions.  
   - *Applicability*: All trajectories start with `inspect` to validate prerequisites.  

2. **Expand Outermost Groups First**:  
   - Expand `store`, `period`, or `account` groups in the order they appear in the required output (e.g., `store_expanded` for store handoffs).  
   - *Applicability*: Trajectories like **R01** (store), **R02** (period), and **R03** (account) expand groups sequentially.  
   - *Counterexample*: **R11** failed by expanding `period` before loading the dictionary.  

3. **Load Dictionary if Required**:  
   - Use `load_dictionary` before `index_accounts` if `dictionary_attached` is a prerequisite.  
   - *Applicability*: **R04**, **R06**, and **R10** load the dictionary early.  
   - *Counterexample*: **R14** failed to load the dictionary after expanding store.  

4. **Index Accounts After Group Expansion**:  
   - Use `index_accounts` after expanding relevant groups (e.g., `store_expanded`, `period_expanded`).  
   - *Applicability*: **R03**, **R05**, and **R07** index accounts after expanding groups.  
   - *Counterexample*: **R12** failed to index accounts without prior expansions.  

5. **Map Lines and Aggregate for Totals**:  
   - Use `map_lines` to assign reporting lines, then `aggregate` for totals (e.g., `store_totals`).  
   - *Applicability*: **R05**, **R07**, and **R10** use `map_lines` and `aggregate` in sequence.  
   - *Counterexample*: **R15** failed to map lines before aggregation.  

6. **Publish Only When All Prerequisites Are Met**:  
   - Ensure `required_output` (e.g., `store_expanded`, `mapped_rows`) is available before `publish`.  
   - *Applicability*: **R01**, **R03**, and **R07** publish after completing all steps.  
   - *Counterexample*: **R18** published prematurely, leading to rejection.  

#### **Unresolved Cases**  
- **Order of Group Expansion**:  
  - Trajectories like **R05** and **R06** show flexibility in expanding groups (e.g., `account_expanded` before `period_expanded`). However, **R11** and **R12** failed due to incorrect order.  
  - *Rule*: Expand groups in the order they appear in the required output (e.g., `store` → `period` → `account`).  

- **Skipping Steps When Outputs Are Preloaded**:  
  - **R04** and **R06** skip some expansions if outputs like `account_index` are already present.  
  - *Rule*: Check `available_outputs` via `inspect` to avoid redundant steps.  

#### **Key Observations**  
- **Prerequisite Checks**: Always validate prerequisites (e.g., `dictionary_attached` for `index_accounts`) to avoid voids.  
- **Efficiency**: Optimal trajectories (e.g., **R03**, **R07**) minimize steps by reusing outputs (e.g., `store_expanded` for multiple tasks).  
- **Error Prevention**: Failed cases (e.g., **R11**, **R12**) highlight the need for strict prerequisite validation.  

#### **Skill Summary**  
This skill ensures efficient processing by:  
1. Inspecting the worksheet.  
2. Expanding groups in the required order.  
3. Loading dictionaries and indexing accounts as needed.  
4. Mapping lines and aggregating totals.  
5. Publishing only when all prerequisites are met.  
Unresolved cases (e.g., group expansion order) require further validation based on specific task requirements.