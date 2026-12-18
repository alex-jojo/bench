---
name: dependency-r06-r02
description: |
  Skill: Direct Expansion for Period Key Materialization
---

### Skill: Direct Expansion for Period Key Materialization  
**Rule**: If the required output is `period_expanded`, expanding the period group directly achieves the target without needing intermediate steps like mapping or aggregation.  
**Applicability**: Valid when the worksheet already contains the necessary base data (`base_worksheet`) and the period group is not nested within other groups (e.g., store or account).  
**Unresolved Cases**:  
- **Untested Possibility**: If the period group is nested within another group (e.g., store), expansion might require first opening outer groups (e.g., `expand_store`), but this is not confirmed here.  
- **Rule Exclusion**: This trajectory does not involve mapping (`map_lines`) or aggregation (`aggregate`), so their necessity for `period_expanded` is not established.  

**Citation**: Trajectory `R02` demonstrates that `expand_period` alone suffices for the target, with no need for additional steps. The terminal success confirms this approach works in this context.  

**Note**: This rule is context-specific and cannot be generalized to all scenarios. Other workflows may require additional operations depending on data structure.
