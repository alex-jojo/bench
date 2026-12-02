---
name: dependency-r08-r10
description: |
  Reporting-Line Assignment Workflow with Group Expansion Reuse
---

### Provisional Skill: Reporting-Line Assignment Workflow  
**Purpose**  
Execute a reporting-line assignment workflow by reusing the generalized `expand-group` operation for account and store expansions, while maintaining task-specific logic for mapping and publication.

**When to Use**  
- When the required output is `mapped_rows` and the worksheet contains `account_index` and `source_rows` in `starting_stock`.  
- When period expansion is not explicitly required, and `period_expanded` is already available.  

**Inputs / Expected Context**  
- `account_index` and `source_rows` must be present in `starting_stock`.  
- `period_expanded` must already be available (not explicitly required here).  
- The worksheet must not contain `account_expanded` or `store_expanded` in `available_outputs`.  

**Workflow**  
1. **Expand Account Group**:  
   ```text  
   [reuse skill: expand-group | when: expand_account | provides: account_expanded]  
   ```  
   - Verify `account_expanded` appears in `available_outputs` after expansion.  

2. **Load Dictionary**:  
   - Attach the account dictionary to link source accounts to reporting lines using `load_dictionary`.  

3. **Expand Store Group**:  
   ```text  
   [reuse skill: expand-group | when: expand_store | provides: store_expanded]  
   ```  
   - Confirm `store_expanded` is added to `available_outputs` after expansion.  

4. **Map Lines**:  
   - Execute `map_lines` to assign reporting lines to original postings.  

5. **Publish**:  
   - Submit the worksheet for delivery using `publish` once `mapped_rows` is achieved.  

**Verification**  
- Ensure `account_expanded` and `store_expanded` are present in `available_outputs` after expansion.  
- Confirm `mapped_rows` is generated and publication succeeds without irreversible failures.  

**Constraints / Guardrails**  
- **Outermost Group Requirement**: Expanding non-outermost groups voids the candidate. Always verify group status before expansion.  
- **No Redundancy**: This skill does not handle aggregation; it only orchestrates group expansion and mapping.  
- **Period Flexibility**: `expand_period` may be an alternative prerequisite if period-based grouping is required, though this trajectory does not confirm its necessity.  

**Output**  
- The final worksheet containing `mapped_rows` and ready for publication.
