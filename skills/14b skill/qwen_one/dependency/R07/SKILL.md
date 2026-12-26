

### Reusable Skill: **Dependency-Driven Output Generation with Prerequisite Validation**

#### **Supported Rules**
1. **Identify Required Output**:  
   - Determine the target output (e.g., `period_expanded`, `account_index`, `mapped_rows`, `store_totals`) from the work order's `required_output` field.  
   - Example: For `required_output: "store_totals"`, the final step is `aggregate`, but prerequisites include `mapped_rows` and `store_expanded`.

2. **Prerequisite Validation**:  
   - Before applying a tool, verify that its prerequisites are met (e.g., `index_accounts` requires `dictionary_attached`; `map_lines` requires `account_index` and `source_rows`).  
   - If a prerequisite is missing, prioritize loading it (e.g., `load_dictionary` before `index_accounts`).

3. **Order of Operations**:  
   - Expand groups in a logical sequence:  
     - **Period → Account → Store** (if required by downstream steps like `mapped_rows` or `store_totals`).  
     - Example: For `store_totals`, expand `period`, then `account`, then `store` to generate `source_rows`.  
   - Apply tools in dependency order:  
     - `index_accounts` → `map_lines` → `aggregate` (for `store_totals`).  

4. **Publish When Ready**:  
   - Submit the worksheet only when the `required_output` is present and no further processing is needed.  
   - Example: For `required_output: "account_expanded"`, publish immediately after `expand_account` completes.

#### **Unresolved Alternatives**
- **Ambiguous Prerequisite Chains**:  
  - If `dictionary_attached` is missing but not explicitly required (e.g., `required_output: "period_expanded"`), skip `load_dictionary`.  
  - Example: In R01, `dictionary_attached` was unused, so it was omitted.  

- **Tool Ordering Flexibility**:  
  - For `mapped_rows`, `expand_store` and `index_accounts` can be reordered if `source_rows` and `account_index` are generated independently.  
  - Example: R05 and R06 both succeeded with different `index_accounts`/`expand_store` orders.

#### **Key Observations from Trajectories**
- **Success Factors**:  
  - Directly addressing the `required_output` (e.g., R03: `store_expanded` via `expand_store`).  
  - Prerequisite fulfillment (e.g., R06: `load_dictionary` before `index_accounts`).  

- **Failure Patterns**:  
  - Missing prerequisites (e.g., R11: `expand_account` failed without `dictionary_attached`).  
  - Premature publication (e.g., R18: `publish` rejected due to missing `source_rows`).  

#### **Application Example**
For a work order requiring `store_totals`:  
1. Check if `dictionary_attached` is present. If not, run `load_dictionary`.  
2. Expand `period`, then `account`, then `store` to generate `source_rows`.  
3. Run `index_accounts` to create `account_index`.  
4. Apply `map_lines` to produce `mapped_rows`.  
5. Aggregate using `aggregate` to generate `store_totals`.  
6. Publish when `store_totals` is available.  

This skill ensures minimal calls by reusing existing outputs and validating dependencies before execution.