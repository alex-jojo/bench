

### Reusable Skill: **"Materialize Key Dimensions and Map Data for Publication"**

#### **Supported Rules**  
1. **Inspect First**: Begin with `inspect` to identify missing outputs and available resources.  
   - *Applicability*: All trajectories (e.g., R01, R03, R05) start with `inspect` to validate prerequisites.  
   - *Counterexample*: R11 failed due to skipping `inspect` and directly expanding `period`.  

2. **Expand Required Groups**: Expand `account`, `period`, or `store` groups if the target requires materialization (e.g., `account_expanded`, `period_expanded`, `store_expanded`).  
   - *Applicability*: R01–R03, R08, R10.  
   - *Unresolved*: If multiple groups are needed (e.g., R07), prioritize based on the target (e.g., `store_expanded` for store handoff).  

3. **Load Dictionary if Needed**: Use `load_dictionary` before `map_lines` if the target requires reporting lines (e.g., `mapped_rows`).  
   - *Applicability*: R05, R06, R10.  
   - *Counterexample*: R13 failed because `index_accounts` was skipped after expanding `account`.  

4. **Index Accounts if Required**: Use `index_accounts` to link source accounts to supplier keys (e.g., for `mapped_rows` or `store_totals`).  
   - *Applicability*: R06, R07, R10.  
   - *Unresolved*: If `account_index` is already present (e.g., R09), skip it.  

5. **Map Lines and Aggregate**:  
   - Use `map_lines` to assign reporting lines (`mapped_rows`).  
   - Use `aggregate` to produce totals (`store_totals`).  
   - *Applicability*: R07, R10.  
   - *Counterexample*: R17 failed because `aggregate` was applied prematurely without `mapped_rows`.  

6. **Publish Only When All Prerequisites Are Met**:  
   - Ensure the required output (e.g., `account_expanded`, `mapped_rows`, `store_totals`) is present.  
   - *Applicability*: R03, R05, R07.  
   - *Counterexample*: R18 failed due to missing `store_expanded` before publishing.  

#### **Unresolved Cases**  
- **Order of Expansions**: Some trajectories (e.g., R03) expand all groups (`account`, `period`, `store`), while others (e.g., R05) skip some.  
- **Dependency on Starting Stock**: Trajectories with pre-existing outputs (e.g., R09) may skip steps like `index_accounts`.  
- **Handling Failures**: If a step fails (e.g., R11), the skill should detect voided candidates and retry with adjusted prerequisites.  

#### **Key Observations**  
- **Efficiency**: Optimal paths (e.g., R03, R07) minimize steps by reusing outputs (e.g., `account_expanded` from starting stock).  
- **Prerequisite Checks**: Skipping `inspect` or performing actions without prerequisites leads to voids (e.g., R11, R13).  
- **Adaptability**: The skill must dynamically adjust based on the target (e.g., `dictionary_attached` for R04 vs. `mapped_rows` for R05).  

This skill balances prerequisite checks, resource reuse, and sequential processing to ensure publication success with minimal calls.