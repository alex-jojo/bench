---
name: dependency-r08-r12
description: |
  Provisional Skill: **Load Dictionary Prerequisite Dependency**
---

### Provisional Skill: **Load Dictionary Prerequisite Dependency**

**Purpose**  
Ensure the `load_dictionary` tool is preceded by necessary group expansions and indexing to avoid candidate voidance.

**When to Use**  
When loading a dictionary (`dictionary_attached`) requires materializing group keys (e.g., `account_expanded`) and building the batch index (`account_index`) through prerequisite expansions.

**Inputs / Expected Context**  
- A group name (e.g., `account`, `period`, `store`) to expand.  
- The worksheet must contain the supplier's batch and any prerequisite outputs (e.g., `account_index`, `dictionary_attached`).  
- No prior expansion of the same group may have been applied by the supplier or during this order.  

**Workflow**  
1. **[reuse skill: expand-group-to-materialize-key | when: group expansion needed | provides: group key output]**  
   - Expand the target group (e.g., `account`) to unlock its key output (`account_expanded`).  
2. **Verify** the expanded output (`account_expanded`) is available in `available_outputs`.  
3. **Build the batch index** using `index_accounts` to prepare for dictionary attachment.  
4. **Load the dictionary** via `load_dictionary` after ensuring all prerequisites are met.  

**Verification**  
Confirm the expanded group key (e.g., `account_expanded`) and `account_index` are present in `available_outputs` before attempting `load_dictionary`. If prerequisites are missing, the candidate is voided.  

**Constraints / Guardrails**  
- **Single-use**: Reusing the same group expansion voids the candidate.  
- **Prerequisites**: Group expansion and indexing must precede `load_dictionary`.  
- **Irreversibility**: Missing prerequisites (e.g., unexpanded groups) permanently void the candidate.  

**Output**  
The `dictionary_attached` output, guaranteed only after successful group expansion, indexing, and dictionary loading.
