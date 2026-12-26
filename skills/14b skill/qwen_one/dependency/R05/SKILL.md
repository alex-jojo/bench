

### Reusable Skill: **Ordered Expansion and Prerequisite Fulfillment**

#### **Supported Rules**
1. **Identify Required Output**  
   - Determine the target output (e.g., `account_expanded`, `store_totals`) from the work order's `required_output` field.  
   - Example: For `required_output: "store_totals"`, the chain includes `expand_store`, `map_lines`, and `aggregate`.

2. **Prerequisite Validation**  
   - Before applying a tool, ensure its prerequisites are met (e.g., `map_lines` requires `dictionary_attached` and `source_rows`).  
   - Example: In **R05**, `load_dictionary` was performed before `map_lines` to satisfy dependencies.

3. **Ordered Expansion**  
   - Expand groups in the sequence: `account` → `period` → `store` (if needed).  
   - Example: **R03** (store handoff) required `expand_account`, then `expand_period`, then `expand_store`.

4. **Minimal Processing**  
   - Reuse existing outputs (e.g., `base_worksheet`, `account_index`) to avoid redundant steps.  
   - Example: **R02** reused `account_index` from `starting_stock` instead of regenerating it.

5. **Publish When Ready**  
   - Submit only when the worksheet contains the `required_output` and no further steps are needed.  
   - Example: **R03** published after `expand_store` completed `source_rows`.

---

#### **Applicability**
- **Success Cases**:  
  - **R03**, **R05**, **R06**, **R07**, **R08** followed the ordered expansion and prerequisite rules.  
  - **R10** added extra steps (e.g., `inspect`) but still succeeded by ensuring all dependencies were met.  

- **Failure Cases**:  
  - **R11** failed because `expand_period` was attempted without `account_index` (prerequisite missing).  
  - **R12** failed due to `load_dictionary` being delayed until after expansions, which may have been invalid.  
  - **R18** and **R19** had rejected publications because required outputs (e.g., `source_rows`) were incomplete.

---

#### **Unresolved Alternatives**
- **Order Flexibility**:  
  - In **R09**, `expand_store` was performed before `index_accounts`, which deviated from the typical `account` → `period` → `store` sequence but still succeeded.  
  - **Rule**: While the standard order is `account` → `period` → `store`, some cases may allow flexibility if dependencies are explicitly satisfied.  

- **Dictionary Timing**:  
  - **R04** loaded the dictionary early, while **R05** delayed it until after `expand_store`. Both succeeded, suggesting `load_dictionary` can be placed flexibly unless `map_lines` is required.  

- **Aggregation Scope**:  
  - **R07** used `aggregate` after `map_lines`, while **R20** attempted it prematurely (but failed).  
  - **Rule**: `aggregate` should only be called after `mapped_rows` is available.

---

#### **Summary**  
This skill emphasizes **prerequisite validation**, **ordered expansion**, and **minimal processing** to achieve the deliverable. Success depends on ensuring dependencies are met and avoiding invalid operations (e.g., expanding groups without required indices). Unresolved cases highlight flexibility in certain steps but require careful dependency tracking.