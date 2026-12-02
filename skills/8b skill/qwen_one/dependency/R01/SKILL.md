

### Reusable Skill: **Target-Specific Toolchain Execution with Dependency Checks**

#### **Supported Rules**
1. **Direct Mapping Rule**  
   - **If** the required output is `period_expanded`, `store_expanded`, `account_expanded`, or `dictionary_attached`, **use** the corresponding tool:  
     - `expand_period` → `period_expanded`  
     - `expand_store` → `store_expanded`  
     - `expand_account` → `account_expanded`  
     - `load_dictionary` → `dictionary_attached`  
   - **Applicability**: Trajectories like **R01**, **R02**, **R03**, **R04** directly use these tools for their required outputs.  
   - **Unresolved Case**: If the starting stock already includes the output (e.g., `dictionary_attached` in R04), avoid redundant steps.  

2. **Dependency Chain Rule**  
   - **If** the required output is `mapped_rows`, **execute**:  
     1. `load_dictionary` (to attach the dictionary)  
     2. `expand_account` (to materialize source account codes)  
     3. `map_lines` (to assign reporting lines)  
   - **Applicability**: Trajectories like **R05**, **R06**, **R10** follow this chain.  
   - **Unresolved Case**: If `account_expanded` is already available (e.g., from R03), skip `expand_account`.  

3. **Aggregation Rule**  
   - **If** the required output is `store_totals`, **execute**:  
     1. `map_lines` (to generate `mapped_rows`)  
     2. `aggregate` (to compute totals by grouping keys)  
   - **Applicability**: Trajectories like **R07**, **R10** use this sequence.  
   - **Unresolved Case**: If `mapped_rows` is missing, ensure prior steps (e.g., `load_dictionary`, `expand_account`) are completed.  

4. **Validation Rule**  
   - **Always** inspect the worksheet (`inspect`) before and after critical steps to confirm available outputs and avoid irreversible failures (e.g., **R11**, **R12** failures due to missing prerequisites).  

#### **Applicability and Unresolved Cases**
- **Applicability**: Rules apply across all trajectories where the required output is explicitly defined (e.g., `period_expanded` in R01, `mapped_rows` in R05).  
- **Unresolved Cases**:  
  - **Order of expansions**: Some trajectories expand `period`, `store`, and `account` in sequence (e.g., R03, R08), while others prioritize different groups (e.g., R05).  
  - **Optional steps**: Trajectories like R09 and R14 fail due to missing prerequisites (e.g., `index_accounts` not executed), highlighting the need for dependency checks.  
  - **Publication timing**: Ensure all required outputs are present before publishing (e.g., R08’s rejected publication due to missing `mapped_rows`).  

#### **Skill Summary**
This skill enables efficient execution by mapping required outputs to specific tools, enforcing dependency chains, and validating intermediate states. It prioritizes minimal steps while avoiding irreversible errors through inspections and prerequisite checks. Unresolved cases (e.g., expansion order, optional steps) require further context-specific analysis.