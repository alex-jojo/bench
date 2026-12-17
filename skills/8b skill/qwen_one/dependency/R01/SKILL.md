

### Reusable Skill: **Group Expansion and Mapping Workflow**

**Supported Rules:**
1. **Group Expansion Dependency**:  
   - Expand the outermost required group (e.g., `period_expanded`, `store_expanded`, `account_expanded`) first.  
   - **Applicability**: Required when the target output involves materializing a group (e.g., "Hand off the worksheet with the period key materialized").  
   - **Counterexample**: Trajectory `R11` failed to expand `store_expanded` after missing prerequisites (e.g., `dictionary_attached`).  

2. **Dictionary Loading for Mapping**:  
   - Load the dictionary (`load_dictionary`) before mapping lines (`map_lines`).  
   - **Applicability**: Required for tasks involving reporting lines (e.g., "Deliver original postings with a reporting line").  
   - **Counterexample**: Trajectory `R12` failed to load the dictionary before attempting to expand `store_expanded`.  

3. **Aggregation After Mapping**:  
   - Aggregate (`aggregate`) only after mapping lines (`map_lines`) and ensuring all source data is processed.  
   - **Applicability**: Required for totals (e.g., "Deliver one signed total per period, store").  
   - **Counterexample**: Trajectory `R17` failed to aggregate after mapping lines, leading to publication rejection.  

4. **Publish Only When Ready**:  
   - Publish (`publish`) only after all required outputs (e.g., `mapped_rows`, `store_totals`, `period_expanded`) are available.  
   - **Applicability**: Ensures the worksheet meets the delivery requirements.  
   - **Counterexample**: Trajectory `R18` published prematurely, resulting in rejection.  

**Unresolved Cases**:  
- **Order of Independent Expansions**: Trajectories like `R02` and `R08` expand `period` and `store` in parallel, but the skill assumes sequential expansion unless explicitly stated.  
- **Prerequisite Checks**: Some trajectories (e.g., `R09`, `R14`) failed due to missing prerequisites, highlighting the need for explicit `inspect` steps to validate availability.  

**Applicability**:  
This skill works for tasks requiring group expansion, dictionary integration, and mapping/aggregation. It avoids redundant steps (e.g., re-expanding groups already in `starting_stock`) and prioritizes prerequisites to prevent irreversible failures.  

**Example**:  
For a "Store handoff" task, the workflow would be:  
1. `expand_store` → 2. `index_accounts` → 3. `load_dictionary` → 4. `map_lines` → 5. `aggregate` → 6. `publish`.  

**Note**: Adjust steps based on `starting_stock` and required output. Always use `inspect` to verify prerequisites before critical operations.