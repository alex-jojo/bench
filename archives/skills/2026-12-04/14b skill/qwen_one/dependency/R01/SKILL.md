

### Reusable Skill: **Targeted Expansion and Publication Workflow**

#### **Supported Rules**
1. **Identify Required Output**:  
   - Determine the `required_output` from the work order's `target` (e.g., `period_expanded`, `store_expanded`, `mapped_rows`, etc.).  
   - **Example**: For "Store handoff" (`required_output: store_expanded`), prioritize `expand_store` if not in `starting_stock`.

2. **Check Prerequisites**:  
   - Before applying a tool, verify that its prerequisites are met (e.g., `map_lines` requires `dictionary_attached` and `account_expanded`).  
   - **Example**: If `required_output` is `mapped_rows`, ensure `dictionary_attached` and `account_expanded` are present before calling `map_lines`.

3. **Avoid Redundant Steps**:  
   - Skip tools if their output is already in `starting_stock` (e.g., if `store_expanded` is in `starting_stock`, do not call `expand_store`).  
   - **Example**: In R02, `account_index` was in `starting_stock`, so `index_accounts` was skipped.

4. **Publish When Ready**:  
   - Submit the worksheet only when the `required_output` is present and all dependencies are satisfied.  
   - **Example**: In R03, `publish` was called after `account_expanded` and `source_rows` were generated.

#### **Applicability**
- **Success Cases**:  
  - R01–R10: All followed the rule of expanding only required groups, avoiding redundant steps, and publishing after prerequisites were met.  
  - **Key Pattern**: Minimum steps (e.g., R03 used 4 steps for 3 required outputs, achieving 100% efficiency).

- **Failed Cases**:  
  - R11–R20: Failed due to **prerequisite violations** (e.g., R11 called `expand_store` without `dictionary_attached`) or **unnecessary steps** (e.g., R19 published before `dictionary_attached` was achieved).

#### **Unresolved Alternatives**
- **Order of Expansions**:  
  - When multiple expansions are needed (e.g., `expand_period`, `expand_store`, `expand_account`), the optimal order is unclear.  
  - **Example**: R08 expanded `period`, `store`, then `account`, but R03 expanded `period`, `store`, then `account`—both succeeded, but no definitive rule exists for ordering.

- **Dictionary Attachment**:  
  - `load_dictionary` is required for `map_lines`, but its timing (early vs. late) depends on whether `account_index` is already available.  
  - **Example**: R05 loaded the dictionary before `expand_account`, while R06 did it after `index_accounts`.

#### **Implementation Notes**
- Use `inspect` sparingly to confirm available outputs and avoid redundant calls.  
- For aggregation (`store_totals`), ensure `mapped_rows` is present before calling `aggregate`.  
- Always validate that `required_output` is in `available_outputs` before publishing.  

**Cited Trajectories**:  
- Success: R01–R10 (e.g., R05: `load_dictionary` → `expand_account` → `map_lines`).  
- Failures: R11 (prerequisite missing), R19 (published without `dictionary_attached`).