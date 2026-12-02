---
name: dependency-r07-r04
description: |
  Provisional Skill: Direct Indexing with Prerequisite Expansion
---

### Provisional Skill: Direct Indexing with Prerequisite Expansion  
**Purpose**  
Produce an account index directly when a dictionary is pre-attached, leveraging prerequisite group expansions as foundational steps.  

**When to Use**  
When the target deliverable is `account_index` and `dictionary_attached` is already present in starting_stock, and no grouping expansions are required.  

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Pre-attached dictionary (`dictionary_attached`) in starting_stock  
- No pre-existing expanded groups or indexes  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: no expansions needed | provides: expanded groups and account index]  
2. Publish the worksheet to complete the deliverable  

**Verification**  
Confirm `account_index` is available in `available_outputs` post-indexing.  

**Constraints / Guardrails**  
- Requires `dictionary_attached` to be pre-attached  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 2 calls)  
- Failure to complete prerequisite steps voids the candidate  

**Output**  
Provides the `account_index` required as a prerequisite for downstream operations like reporting-line assignment and dictionary attachment.
