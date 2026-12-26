---
name: dependency-r12-r19
description: |
  Provisional Skill: Dictionary Attachment Protocol
---

### Provisional Skill: Dictionary Attachment Protocol

**Supported Rule:**  
To fulfill a work order requiring `dictionary_attached`, the `load_dictionary` tool must be invoked explicitly. This is the only path to produce the required output, as no other tool generates it. The trajectory confirms this: the failed publication in step 4 occurred because `dictionary_attached` was never created (observed in step 4's `available_outputs` list).

**Applicability:**  
- **Mandatory Step:** `load_dictionary` is required when `dictionary_attached` is a target output.  
- **Prerequisites:** No prior expansions (e.g., `expand_account`, `expand_store`) are confirmed as prerequisites in this case, as they were already in `starting_stock`.  

**Unresolved Cases:**  
- **Untested Possibility:** Whether `expand_account` or `expand_store` might be prerequisites for `load_dictionary` (not ruled out by this trajectory).  
- **Alternative Explanation:** The supplier’s batch might already include the dictionary, but the trajectory shows it was not present in `starting_stock` (initial `available_outputs` omitted `dictionary_attached`).  

**Evidence from Trajectory R19:**  
- Step 4’s failed publication confirms the absence of `dictionary_attached` as the root cause.  
- The `load_dictionary` tool was never called, despite being in the `listed_tool_order`.  

**Conclusion:**  
Always invoke `load_dictionary` when `dictionary_attached` is required. Avoid redundant expansions unless `starting_stock` lacks them. This trajectory does not confirm whether other expansions are needed, but it definitively rules out skipping `load_dictionary`.
