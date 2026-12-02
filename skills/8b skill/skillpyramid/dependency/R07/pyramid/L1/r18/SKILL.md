---
name: dependency-r07-r18
description: |
  Ensures store expansion is completed via shared prerequisites
---

### Store Expansion Prerequisite Enforcement

**Purpose**  
Guards against publication attempts missing store expansion by leveraging shared group expansion and indexing operations.

**When to Use**  
When verifying publication readiness and detecting missing `store_expanded` output, which is a required prerequisite for deliverables like `mapped_rows` and `store_totals`.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and pre-attached dictionaries  
- `store_expanded` not present in `available_outputs`  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: store expansion needed | provides: store_expanded]  
2. Confirm `store_expanded` is now available in `available_outputs`  
3. Proceed to publication only if all required outputs (including `store_expanded`) are present  

**Verification**  
Check that `store_expanded` appears in `available_outputs` after the reuse operation completes.

**Constraints / Guardrails**  
- Requires the shared prerequisites skill to be fully executed  
- Cannot be reused once applied (single-use processing)  
- Must be executed before publication  
- Failure to complete shared prerequisites voids the candidate  

**Output**  
Ensures `store_expanded` is available as a prerequisite for publication and downstream operations.
