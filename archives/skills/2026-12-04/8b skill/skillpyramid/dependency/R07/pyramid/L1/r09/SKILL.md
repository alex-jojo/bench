---
name: dependency-r07-r09
description: |
  Provisional Skill: Dictionary Attachment with Prerequisite Expansion
---

### Provisional Skill: Dictionary Attachment with Prerequisite Expansion

**Purpose**  
Attaches the account dictionary to the worksheet and publishes the deliverable, relying on prerequisite group expansions and indexing to ensure required outputs are available.

**When to Use**  
When the deliverable is `dictionary_attached` and the workflow requires expanded group outputs (`period_expanded`, `account_expanded`, `store_expanded`) and an account index (`account_index`) as prerequisites.

**Inputs / Expected Context**  
- Base worksheet with supplier batch  
- Starting_stock containing `base_worksheet` and any pre-attached dictionaries  
- No pre-existing expanded groups or indexes (or explicit reliance on shared prerequisites)  

**Workflow**  
1. [reuse skill: group-expansion-indexing-prerequisites | when: dictionary_attached | provides: expanded groups and account index]  
2. Load the dictionary using `load_dictionary` to produce `dictionary_attached`  
3. Publish the completed worksheet as the deliverable  

**Verification**  
Confirm `dictionary_attached` is present in `available_outputs` and all prerequisite expansions/indexes are successfully completed before publication.

**Constraints / Guardrails**  
- Must be executed after group expansion and indexing prerequisites  
- Cannot be reused once applied (single-use processing)  
- Requires sufficient work units (minimum 2 calls for core steps)  
- Failure to complete prerequisites voids the candidate  

**Output**  
Provides the `dictionary_attached` deliverable, assuming prerequisite group expansions and indexing have been fulfilled via the shared skill.
