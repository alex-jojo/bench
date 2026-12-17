

### Reusable Skill: **Structured Processing with Dependency Checks**

#### **Supported Rules**  
1. **Inspect First**: Begin with `inspect` to identify available outputs and missing prerequisites.  
   - *Applicability*: All tasks require this step to avoid redundant or invalid operations.  
   - *Unresolved*: Trajectories like **R11** failed due to skipping inspection, leading to invalid steps.  

2. **Expand Groups in Order**: Expand `account`, `period`, and `store` groups if required by the target.  
   - *Applicability*: Tasks like **R01** (account), **R02** (store), and **R03** (period) use this pattern.  
   - *Unresolved*: **R13** failed because `expand_period` was applied prematurely without prior `expand_account`.  

3. **Load Dictionary When Needed**: Use `load_dictionary` if the target requires account mapping (e.g., **R04**, **R06**).  
   - *Applicability*: Tasks involving `mapped_rows` or `account_index` depend on this.  
   - *Unresolved*: **R14** failed because `load_dictionary` was skipped, leading to invalid `map_lines`.  

4. **Index Accounts for Mapping**: Use `index_accounts` before `map_lines` to link source accounts to supplier records.  
   - *Applicability*: **R05**, **R06**, and **R07** rely on this.  
   - *Unresolved*: **R17** failed because `aggregate` was applied before `map_lines`, violating dependencies.  

5. **Aggregate for Totals**: Use `aggregate` only after `map_lines` and all expansions are complete.  
   - *Applicability*: **R07** (store totals) and **R10** (mapped rows) follow this.  
   - *Unresolved*: **R15** failed due to premature `map_lines` without `index_accounts`.  

6. **Publish Only When Ready**: Confirm all required outputs (e.g., `account_expanded`, `store_totals`) are present before publishing.  
   - *Applicability*: All successful trajectories (e.g., **R01**, **R07**) follow this.  
   - *Unresolved*: **R18** failed because `period_expanded` was incomplete at publish time.  

#### **Unresolved Cases**  
- **Conflicting Dependencies**: Some tasks (e.g., **R09**) require `load_dictionary` upfront, while others (e.g., **R01**) do not.  
- **Order Variability**: Expansions (`expand_account`, `expand_period`, `expand_store`) may need reordering based on the target.  
- **Optional Steps**: Tools like `aggregate` or `map_lines` are not always required (e.g., **R02** skips mapping).  

#### **Key Takeaways**  
- Prioritize **dependency checks** to avoid voided operations (e.g., **R11**, **R12**).  
- Use **inspect** to dynamically adjust steps based on available outputs.  
- Follow the **expand → index → map → aggregate** workflow for complex tasks, but skip unnecessary steps (e.g., **R01** skips mapping).  

This skill balances efficiency and correctness by ensuring prerequisites are met while allowing flexibility for task-specific variations.