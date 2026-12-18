---
name: dependency-r07-r06
description: |
  Provisional Skill: Reporting-Line Assignment with Reuse of Store Totals Workflow
---

### Provisional Skill: Reporting-Line Assignment with Reuse of Store Totals Workflow

**Supported Rule**: To fulfill a "mapped_rows" deliverable requiring reporting-line assignment, the sequence **load_dictionary → [reuse skill: dependency-r07-r07 | when: index_accounts → map_lines | provides: mapped_rows]** is valid and optimal. This reuses the broader skill's critical mapping path while preserving the dictionary-attachment prerequisite.

**Applicability**:  
- **Required**: The starting_stock must include `source_rows`, and the worksheet must already contain `base_worksheet`, `account_expanded`, `period_expanded`, and `store_expanded`.  
- **Excludes**: Skipping `load_dictionary` or `index_accounts` would void the candidate (as observed in trajectory R06, where missing prerequisites trigger irreversible failure).  

**Unresolved Cases**:  
- **Alternative Orderings**: The evidence does not test whether `expand_*` operations (e.g., `expand_store`) could be reordered independently.  
- **Parallelism**: The trajectory assumes linear processing, but the interface allows reordering "independent legal operations" (e.g., expanding multiple groups concurrently).  

**Citation**: Trajectory R06 demonstrates success with this sequence, achieving the target output in 4 calls. No failed steps or voided candidates occurred, confirming the validity of this workflow under the recorded conditions.  

**Note**: This rule applies to the specific instance and does not generalize to all scenarios (e.g., workflows requiring aggregation or dictionary detachment).
