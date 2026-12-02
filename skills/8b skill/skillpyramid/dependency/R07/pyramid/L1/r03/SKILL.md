---
name: dependency-r07-r03
description: |
  Provisional Skill: **Direct Expansion for Store Key Materialization**
---

### Provisional Skill: **Direct Expansion for Store Key Materialization**

**Purpose**  
Materializes the `store_expanded` output by reusing foundational group expansion operations from a shared prerequisite skill.

**When to Use**  
When the target deliverable explicitly requires `store_expanded` as the final output, and the broader group expansion prerequisites are already fulfilled by a shared skill.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Pre-existing `group-expansion-indexing-prerequisites` skill execution (providing `period_expanded`, `account_expanded`, `store_expanded`, and `account_index`)  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: store expansion needed | provides: store_expanded]  
2. Confirm `store_expanded` is present in `available_outputs` before proceeding to publication  

**Verification**  
Validate that `store_expanded` exists in `available_outputs` and no other expansion steps are required for the deliverable.  

**Constraints / Guardrails**  
- Depends on prior execution of `group-expansion-indexing-prerequisites`  
- Cannot be reused if the prerequisite skill has already been applied  
- Requires sufficient work units (minimum 1 call for reuse)  
- Failure to confirm `store_expanded` voids the candidate  

**Output**  
Provides the `store_expanded` output required for deliverables like `mapped_rows` or `store_totals`, leveraging shared group expansion capabilities.
