---
name: dependency-r07-r15
description: |
  Ensures store group expansion prerequisite for mapping and aggregation workflows
---

### Store Group Expansion Prerequisite for Mapping and Aggregation

**Purpose**  
Guarantees the `store_expanded` output is available before mapping operations, which is critical for generating store-level totals.

**When to Use**  
When workflows require mapping (`map_lines`) or aggregation (`aggregate`) but lack the `store_expanded` output, ensuring the store group is expanded first.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- No pre-existing `store_expanded` output  
- Sufficient work units (minimum 1 call)  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: store expansion needed | provides: expanded store group]  
2. Perform `map_lines` to assign reporting lines  
3. Perform `aggregate` to produce `store_totals`  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` before proceeding to mapping operations.  

**Constraints / Guardrails**  
- Must be executed before `map_lines` or `aggregate`  
- Cannot be reused once applied (single-use processing)  
- Requires the full group-expansion-indexing-prerequisites workflow to be completed  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `store_expanded` output required as a prerequisite for mapping and aggregation operations.
