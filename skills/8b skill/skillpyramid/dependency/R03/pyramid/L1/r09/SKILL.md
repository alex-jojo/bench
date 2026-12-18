---
name: dependency-r03-r09
description: |
  Attach dictionary and publish when deliverable is dictionary_attached, reusing group expansion
---

### Provisional Skill: Dictionary Attachment and Publication

**Purpose**  
Attach the dictionary and publish when the deliverable is `dictionary_attached`, reusing the `expand-group` skill for foundational group expansion.

**When to Use**  
Use this skill when the target requires `dictionary_attached` as the sole deliverable, and the workflow includes a prerequisite group expansion (e.g., `store_expanded`, `account_expanded`, or `period_expanded`).

**Inputs / Expected Context**  
- The worksheet must contain the base worksheet and any required preconditions (e.g., `dictionary_attached` for account expansion).  
- The group to expand (store, account, or period) must be specified as a prerequisite.  

**Workflow**  
1. [reuse skill: expand-group | when: group expansion needed | provides: expanded group output]  
2. Load the dictionary (`load_dictionary`) to produce `dictionary_attached`.  
3. Publish the worksheet to submit the `dictionary_attached` deliverable.  

**Verification**  
Check that the `dictionary_attached` output is present in `available_outputs` after `load_dictionary` and that the workflow completes with `publication_accepted`.

**Constraints / Guardrails**  
- This skill assumes group expansion is a prerequisite and cannot handle workflows requiring additional steps (e.g., mapping, indexing).  
- If the dictionary is already attached in `starting_stock`, the `load_dictionary` step would be redundant and void the order.  

**Output**  
The `dictionary_attached` output is available for submission, with foundational group expansion handled via `expand-group`.
