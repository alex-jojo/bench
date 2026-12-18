---
name: dependency-r03-r14
description: |
  Ensure dictionary is loaded before group expansion to prevent candidate voiding.
---

### Dependency Order for Expansion Safety  
**Purpose**  
Ensure the dictionary is loaded before expanding groups to avoid irreversible failures from redundant or misordered operations.  

**When to Use**  
Use this skill when the dictionary is a prerequisite for group expansion steps, and the starting stock already includes `dictionary_attached`.  

**Inputs / Expected Context**  
- The worksheet must contain `dictionary_attached` from prior steps.  
- The expansion workflow (e.g., `expand_store`, `expand_account`, `expand_period`) must follow this skill.  

**Workflow**  
1. Verify `dictionary_attached` is present in `available_outputs`.  
2. [reuse skill: expand-group | when: expand_store | provides: store_expanded]  
3. Confirm the expansion tool produces valid output without voiding candidates.  

**Verification**  
Check that `dictionary_attached` precedes the expansion tool in the operation log and that no expansion voids the candidate.  

**Constraints / Guardrails**  
- Loading the dictionary after expansions voids the candidate.  
- This skill only governs dictionary-precedence; actual group expansion is delegated to `expand-group`.  
- Cannot handle multiple group expansions or workflows requiring additional steps.  

**Output**  
The worksheet contains valid group expansion (`store_expanded`) without candidate voiding.
