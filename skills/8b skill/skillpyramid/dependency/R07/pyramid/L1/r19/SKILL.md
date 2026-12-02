---
name: dependency-r07-r19
description: |
  Validates publication readiness by reusing foundational group expansion and indexing operations
---

### Dependency R07-R19: Publication Validation with Prerequisite Reuse  

**Purpose**  
Verifies that all required outputs (including prerequisites from group expansion and account indexing) are present before attempting publication, leveraging reusable foundational operations.  

**When to Use**  
When workflows require confirming the presence of critical outputs like `account_index`, `period_expanded`, `account_expanded`, and `store_expanded` before publishing, ensuring all prerequisites are fulfilled through delegated operations.  

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- Availability of `group-expansion-indexing-prerequisites` skill to handle foundational steps  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: foundational prerequisites | provides: expanded groups and account index]  
2. Inspect worksheet to confirm `account_index` and expanded groups (`period_expanded`, `account_expanded`, `store_expanded`) are in `available_outputs`  
3. If all prerequisites are met, proceed to `publish`; otherwise, fail with missing output indication  

**Verification**  
Confirm `account_index` and expanded groups are present in `available_outputs` before publication attempt.  

**Constraints / Guardrails**  
- Requires execution of `group-expansion-indexing-prerequisites` first  
- Cannot proceed without all four foundational outputs  
- Work unit cost: 1 call for inspection, 0 for publication  
- Failure to meet prerequisites voids the candidate  

**Output**  
Validates prerequisite fulfillment and enables safe publication of target deliverables.
