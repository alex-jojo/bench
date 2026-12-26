---
name: dependency-r06-r01
description: |
  Provisional Skill: Direct Group Expansion with Reuse
---

### Provisional Skill: Direct Group Expansion with Reuse  
**Direct Expansion for Required Output**  
When the target deliverable explicitly requires an output like `account_expanded`, apply the [reuse skill: direct-group-expansion | when: direct group expansion needed | provides: expanded group output] to satisfy the requirement without intermediate steps. This approach minimizes calls and aligns with trajectory R01's success pattern.  

### Observations & Applicability:  
- **Established**: In R01, `expand_account` produced `account_expanded`, which matched the required output, enabling immediate publication.  
- **Untested Possibilities**: Other tools (e.g., `load_dictionary`, `index_accounts`) might interact with expansion tools in different workflows, but this trajectory does not explore such dependencies.  
- **Rules Out**: No evidence supports needing additional steps (e.g., mapping or aggregation) to achieve `account_expanded` in this context.  

### Reservations:  
This rule applies only to cases where the required output is a direct product of an expansion tool. For deliverables requiring derived outputs (e.g., `store_totals`), alternative steps (e.g., `aggregate`) would be necessary. A single example cannot confirm universal applicability.  

**Citation**: Trajectory R01 demonstrates that expansion tools suffice for direct group outputs, but other scenarios may demand additional processing.
