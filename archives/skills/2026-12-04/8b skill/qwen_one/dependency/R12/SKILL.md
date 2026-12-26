

### Reusable Skill: **Target-Oriented Output Generation with Dependency Checks**

#### **Supported Rules**
1. **Inspect First**: Begin by inspecting the worksheet to identify available outputs and missing prerequisites.  
   - *Applicability*: All trajectories start with `inspect` to determine the initial state.  
   - *Unresolved*: If multiple outputs are missing, prioritize based on the required output (e.g., `store_expanded` vs. `dictionary_attached`).  

2. **Expand Groups Sequentially**: Expand groups (e.g., `account`, `store`, `period`) in the order required by the target output.  
   - *Applicability*: Trajectories like R02 (store_expanded) and R03 (period_expanded) expand `account` before `store`/`period`.  
   - *Unresolved*: If the target requires multiple expansions (e.g., `store_expanded`), confirm whether all parent groups (e.g., `account`) must be expanded first.  

3. **Load Dictionary Before Mapping**: For outputs requiring `mapped_rows`, load the dictionary (`load_dictionary`) first.  
   - *Applicability*: R05, R06, and R10 use `load_dictionary` before `map_lines`.  
   - *Unresolved*: If the dictionary is already attached (e.g., R04), skip this step.  

4. **Aggregate After Mapping**: For `store_totals`, perform `aggregate` after `map_lines`.  
   - *Applicability*: R07 and R10 use `map_lines` followed by `aggregate`.  
   - *Unresolved*: If the target requires no aggregation (e.g., R01), skip this step.  

5. **Publish Only When Ready**: Publish the worksheet only after the required output is generated.  
   - *Applicability*: All successful trajectories (R01–R10) publish after completing the required steps.  
   - *Unresolved*: If the required output is not yet generated (e.g., R11–R20), avoid premature publication.  

#### **Unresolved Cases**
- **Order of Expansions**: Some trajectories expand groups in non-standard orders (e.g., R03 expands `account` and `store` before `period`). Determine if this is a dependency or a process choice.  
- **Prerequisite Checks**: Failed trajectories (R11–R20) suggest that missing prerequisites (e.g., `account_expanded`) can void operations. Ensure all dependencies are explicitly validated before applying tools.  

#### **Example Workflow**
1. **Inspect** the worksheet to identify missing outputs.  
2. **Expand** required groups (e.g., `account`, `store`, `period`) in the order dictated by the target.  
3. **Load** the dictionary (`load_dictionary`) if `mapped_rows` or `store_totals` is needed.  
4. **Map** lines (`map_lines`) after the dictionary is loaded.  
5. **Aggregate** data (`aggregate`) for totals if required.  
6. **Publish** once the required output is confirmed.  

This skill balances efficiency with dependency checks, ensuring minimal calls while avoiding irreversible errors.