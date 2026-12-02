

### Reusable Skill: **Targeted Expansion and Processing**

#### **Rules and Applicability**
1. **Identify Required Output**  
   - Determine the target output (e.g., `store_expanded`, `mapped_rows`, `store_totals`) from the work order.

2. **Expansion Order**  
   - For expansion-based outputs (`store_expanded`, `period_expanded`, `account_expanded`):  
     Perform expansions in the **order: store → period → account**.  
     *Example*: R01, R02, R03, R08, R18 (successful cases).  
     *Counterexample*: R11, R12, R13 (failed due to premature expansion of period/account without store).

3. **Dictionary and Indexing**  
   - For `dictionary_attached`: Use `load_dictionary`.  
   - For `account_index`:  
     - Expand `account` (if not in starting_stock).  
     - Apply `index_accounts`.  
     *Example*: R09 (success), R14 (failure due to skipping `expand_account`).

4. **Mapping and Aggregation**  
   - For `mapped_rows`:  
     - Ensure `account_index` and `dictionary_attached` are present (via prior steps).  
     - Apply `map_lines`.  
     *Example*: R05, R06, R10 (success).  
     *Counterexample*: R15, R17 (failed due to missing prerequisites).

   - For `store_totals`:  
     - Ensure `mapped_rows` is present (via above steps).  
     - Apply `aggregate`.  
     *Example*: R07 (success), R20 (failure due to incomplete prerequisites).

5. **Publish Only When Ready**  
   - Verify the required output is in `available_outputs` before publishing.  
   *Example*: R01, R03, R05 (success).  
   *Counterexample*: R18, R19 (published prematurely without required output).

#### **Unresolved Cases**
- **Ambiguous Dependencies**:  
  - Some trajectories (e.g., R16, R17) failed when `map_lines` or `aggregate` was called without explicit checks for prerequisites.  
  - No clear rule for handling cases where multiple expansions or indexing steps are required in parallel (e.g., `store_expanded` and `account_index`).

- **Starting Stock Variability**:  
  - The presence of `account_index`, `dictionary_attached`, or `source_rows` in `starting_stock` may bypass certain steps (e.g., R06, R08), but this is not explicitly encoded in the skill.

#### **Citations**
- **Success Cases**: R01, R03, R05, R07, R08, R10.  
- **Failure Cases**: R11, R12, R13, R15, R16, R17, R18, R19.  
- **Key Observations**:  
  - Premature expansion (e.g., `expand_period` before `expand_store`) leads to failure (R11, R12).  
  - Missing prerequisites (e.g., `account_index` for `map_lines`) causes voided operations (R15, R17).  

**Apply this skill by prioritizing expansion order, validating prerequisites, and publishing only when the required output is fully materialized.**