---
name: dependency-r07-r01
description: |
  Expand Period via Prerequisite Group Expansion
---

### Skill: Expand Period via Prerequisite Group Expansion  
**Purpose**  
Expand the period group to produce `period_expanded` after completing foundational group expansions and account indexing via `group-expansion-indexing-prerequisites`.

**When to Use**  
When the target explicitly requires `period_expanded` and no other grouping expansions (e.g., `store_expanded`, `account_expanded`) are needed. This requires first establishing foundational operations through `group-expansion-indexing-prerequisites`.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- Completion of `group-expansion-indexing-prerequisites` (must appear before this skill in the workflow)  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: group expansion prerequisites | provides: expanded groups and account index]  
2. Inspect worksheet to confirm `period_expanded` is not already available  
3. Execute `expand_period` to produce `period_expanded`  
4. Publish final output  

**Verification**  
Confirm `period_expanded` appears in `available_outputs` and that all prerequisite outputs from `group-expansion-indexing-prerequisites` are present.  

**Constraints / Guardrails**  
- Must be used after `group-expansion-indexing-prerequisites`  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 2 calls)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `period_expanded` output required for deliverables that only need period-level grouping.
