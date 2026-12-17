

### Reusable Skill: **Targeted Expansion and Dependency Chain Execution**

#### **Supported Rules**  
1. **Direct Expansion for Key Outputs**  
   - If the required output is `store_expanded`, `period_expanded`, or `account_expanded`, directly apply `expand_store`, `expand_period`, or `expand_account`, respectively.  
   - **Applicability**: Trajectories like `R01`, `R02`, `R03` show this pattern.  

2. **Dictionary Attachment**  
   - For `dictionary_attached`, use `load_dictionary`.  
   - **Applicability**: Trajectories `R04`, `R05`, `R06` confirm this.  

3. **Reporting Line Mapping**  
   - For `mapped_rows`, execute:  
     - `load_dictionary` (prerequisite for mapping).  
     - `expand_account` (to materialize source accounts).  
     - `map_lines` (to assign reporting lines).  
   - **Applicability**: Trajectories `R05`, `R06`, `R10` follow this sequence.  

4. **Aggregation for Totals**  
   - For `store_totals`, execute:  
     - `load_dictionary` (prerequisite for mapping).  
     - `map_lines` (to generate mapped rows).  
     - `aggregate` (to compute totals).  
   - **Applicability**: Trajectories `R07`, `R10` validate this.  

5. **Index Generation**  
   - For `account_index`, execute:  
     - `expand_account` (to expose account data).  
     - `index_accounts` (to build the index).  
   - **Applicability**: Trajectory `R09` uses this.  

---

#### **Unresolved Cases**  
- **Order of Prerequisites**:  
  - Some tools (e.g., `map_lines`) require both `load_dictionary` and `expand_account` to be completed before execution.  
  - **Counterexample**: Trajectory `R11` fails by attempting `expand_period` before `load_dictionary`, leading to a void.  

- **Optional Expansions**:  
  - Expansions like `expand_store` or `expand_period` may not always be required if the required output is derived through other means (e.g., `store_totals` via `aggregate`).  
  - **Counterexample**: Trajectory `R16` fails by skipping `map_lines` before `aggregate`, causing a void.  

- **Ambiguous Dependencies**:  
  - For outputs like `source_rows`, the required steps (e.g., `expand_store`, `expand_account`, `index_accounts`) are not explicitly mapped in all cases.  

---

#### **Implementation Guidance**  
- **Check Available Outputs**: Use `inspect` to verify prerequisites (e.g., `dictionary_attached` before `map_lines`).  
- **Prioritize Dependencies**: Ensure all prerequisite tools (e.g., `load_dictionary`, `expand_account`) are executed before the target tool.  
- **Avoid Redundant Steps**: Skip expansions if the required output is already available via other tools (e.g., `store_expanded` directly).  

This skill balances efficiency and correctness by aligning tool execution with required outputs and their dependencies, while preserving flexibility for edge cases.