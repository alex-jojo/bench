---
name: dependency-r07-r14
description: |
  Prevents redundant dictionary loading after prerequisite expansions
---

### Provisional Skill: Avoid Redundant Dictionary Loading

**Purpose**  
Prevents unnecessary `load_dictionary` calls by verifying if `dictionary_attached` is already available, but only after ensuring all prerequisite group expansions and account indexing are completed.

**When to Use**  
When workflows require checking for `dictionary_attached` but depend on prior group expansion and account indexing operations to be completed.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- `group_expanded` outputs (`period_expanded`, `account_expanded`, `store_expanded`)  
- `account_index` from indexing operation  
- `available_outputs` containing or lacking `dictionary_attached`  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: prerequisite expansions needed | provides: expanded groups and account index]  
2. Check `available_outputs` for `dictionary_attached`:  
   - If present, skip `load_dictionary` to avoid voiding the candidate  
   - If absent, proceed to load dictionary as needed  

**Verification**  
Confirm `group_expanded` outputs and `account_index` are present before checking `dictionary_attached`. Ensure no redundant `load_dictionary` calls occur when `dictionary_attached` is already available.

**Constraints / Guardrails**  
- Must be used after `group-expansion-indexing-prerequisites` to ensure prerequisites are met  
- Cannot be applied if `dictionary_attached` is already in `available_outputs` without proper prerequisite validation  
- Requires sufficient work units (minimum 1 call for check, plus prerequisites)  
- Failure to complete prerequisites voids the candidate  

**Output**  
Provides safe dictionary loading decision based on prerequisite completion status while avoiding redundant operations.
