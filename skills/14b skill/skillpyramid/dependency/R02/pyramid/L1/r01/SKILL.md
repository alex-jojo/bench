---
name: dependency-r02-r01
description: |
  Provisional Skill: Period Expansion for Key Materialization with Reuse
---

### Provisional Skill: Period Expansion for Key Materialization with Reuse

**Supported Rule**:  
If the required output is `period_expanded` (as in this task's "Period handoff" work order), the necessary action is to apply the `expand_period` tool. This directly produces the required output and satisfies the deliverable. When additional deliverables like `mapped_rows` are required, reuse the shared `index-accounts-map-lines` workflow.

**Applicability**:  
This rule applies when the target worksheet requires materializing a period key and the `period_expanded` output is explicitly listed as the deliverable. The trajectory confirms that `expand_period` is both sufficient and necessary here, as no other operations (e.g., expanding accounts/stores) were required. For tasks requiring `mapped_rows`, the shared `index-accounts-map-lines` workflow can be reused.

**Unresolved Cases**:  
- This single example does not confirm whether `expand_period` is universally required for all "period key materialization" tasks. Alternative paths (e.g., combining `expand_account` + mapping) might exist in other configurations.  
- The evidence rules out the need for `expand_account`, `expand_store`, or `map_lines` in this specific case, as their outputs were not required or present in the worksheet.

**Trajectory Reference**:  
- **ID**: R01  
- **Observations**: `expand_period` produced `period_expanded`, which was the sole required output. Inspection confirmed availability before publication.  
- **Untested Possibility**: Whether `expand_period` could be replaced by a different sequence (e.g., dictionary loading + mapping) in variants of this task.  

**Note**: This rule is provisional and context-dependent. It does not generalize to tasks requiring `account_expanded` or `store_totals`, which involve different tools and dependencies.

[reuse skill: index-accounts-map-lines | when: deliverable requires mapped_rows | provides: generates mapped_rows via account indexing and line mapping]
