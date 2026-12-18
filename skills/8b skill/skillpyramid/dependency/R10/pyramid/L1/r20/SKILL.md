---
name: map-lines-and-aggregate
description: |
  Map original postings to reporting lines and compute aggregated totals for delivery, leveraging reusable group expansion capabilities
---

### Map Lines and Aggregate
**Purpose**  
Map source data to reporting lines and compute aggregated totals for delivery, leveraging reusable group expansion capabilities.

**When to Use**  
When the deliverable requires mapping original postings to reporting lines (`mapped_rows`) and aggregating totals (`store_totals`) after ensuring group expansions are complete.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- Preexisting `account_index` from `index_accounts`  
- Expanded group outputs (`store_expanded`, `period_expanded`, or `account_expanded`) via [reuse skill: expand-group-and-publish | when: expand period | provides: period_expanded], [reuse skill: expand-group-and-publish | when: expand account | provides: account_expanded]  

**Workflow**  
1. **Index Accounts First**  
   - Use `index_accounts` to create `account_index` (prerequisite for mapping).  

2. **Expand Required Groups**  
   - [reuse skill: expand-group-and-publish | when: expand period | provides: period_expanded]  
   - [reuse skill: expand-group-and-publish | when: expand account | provides: account_expanded]  

3. **Map Lines**  
   - Use `map_lines` to assign reporting lines to original postings, producing `mapped_rows`.  

4. **Aggregate Totals**  
   - Apply `aggregate` to compute totals (`store_totals`) for the requested grouping keys.  

5. **Publish Final Output**  
   - Confirm `mapped_rows` and `store_totals` are available via `inspect` before calling `publish`.  

**Verification**  
Validate that `mapped_rows` and `store_totals` exist in `available_outputs` before finalizing with `publish`.  

**Constraints / Guardrails**  
- **Single Expansion per Step**: Group expansions must use [reuse skill: expand-group-and-publish] as atomic steps.  
- **No Intermediate Reuse**: Cannot combine multiple expansions in a single workflow.  
- **Irreversible**: `publish` ends the order; no further processing is allowed after this step.  

**Output**  
Mapped reporting lines (`mapped_rows`) and aggregated totals (`store_totals`) ready for submission.
