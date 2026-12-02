

### Reusable Skill: **Target-Oriented Expansion and Prerequisite Fulfillment**

#### **Rules and Applicability**
1. **Initial Inspection**  
   - Always begin with `inspect` to identify available outputs and missing prerequisites.  
   - **Applicability**: All trajectories (e.g., R01–R20) start with `inspect` to validate initial state.

2. **Hierarchical Expansion Order**  
   - Expand groups in the order of their hierarchy: **store → period → account**.  
   - **Applicability**:  
     - For `store_expanded` (R01), expand `store` directly.  
     - For `period_expanded` (R02), expand `store` first, then `period`.  
     - For `account_expanded` (R03), expand `store`, `period`, then `account`.  
   - **Unresolved Case**: If the target requires a non-hierarchical group (e.g., `dictionary_attached`), prioritize loading the dictionary early (R04, R06).

3. **Intermediate Prerequisites**  
   - Load `dictionary_attached` if required by mapping or indexing steps (R04, R06, R05).  
   - Index accounts (`index_accounts`) before mapping lines (`map_lines`) for `mapped_rows` (R05, R06).  
   - **Unresolved Case**: If the target is `store_totals`, aggregate after ensuring all required groups are expanded (R07).

4. **Direct Publication**  
   - Publish only when the **required output** is available.  
   - **Applicability**:  
     - R01–R03: Publish after expanding the target group.  
     - R04–R07: Publish after fulfilling all prerequisites (e.g., `account_index`, `mapped_rows`).  
   - **Counterexample**: R11–R19 failed due to missing prerequisites (e.g., invalid expansion order, missing dictionary).

#### **Unresolved Alternatives**
- **Order Flexibility**: Some trajectories (e.g., R05, R06) required expanding `account` before `map_lines`, while others (e.g., R07) needed `aggregate` after expansion.  
- **Prerequisite Dependencies**: Loading `dictionary_attached` is critical for `map_lines` but not always required (e.g., R03).  
- **Efficiency Trade-offs**: Some paths (e.g., R10) used extra steps (5 calls) while others (e.g., R03) optimized to 4 calls.  

#### **Skill Summary**
This skill prioritizes **target-specific expansion sequences** and **prerequisite checks** to minimize calls. It adapts to varying targets (e.g., `store_expanded`, `mapped_rows`, `store_totals`) by following hierarchical expansion rules and ensuring all dependencies are met before publication. Unresolved cases involve balancing efficiency with correctness, particularly when prerequisites are optional or non-hierarchical.