---
name: dependency-r08-r10
description: |
  Ensures source_rows are available for mapping by expanding the store group before applying map_lines.
---

### Ensure Source Rows via Store Expansion

**Purpose**  
Guarantees `source_rows` are available for mapping by first expanding the store group using a reusable group expansion skill.

**When to Use**  
When `source_rows` are absent from `starting_stock` and `mapped_rows` is the required output. Assumes store expansion is the sole pathway to `source_rows` in this context.

**Inputs / Expected Context**  
- `starting_stock` lacks `source_rows`.  
- No prior expansion of the store group has been applied by the supplier or during this order.  
- Prerequisite outputs (e.g., `dictionary_attached`) must be available.  

**Workflow**  
1. [reuse skill: expand-group-to-materialize-key | when: store group required | provides: store_expanded]  
2. Verify `store_expanded` appears in `available_outputs`.  
3. Apply `map_lines` to produce `mapped_rows` using the now-available `source_rows`.  

**Verification**  
Confirm `store_expanded` is present in `available_outputs` and matches expected structure. If expansion fails, the candidate is voided.  

**Constraints / Guardrails**  
- Single-use: Reapplying store expansion voids the candidate.  
- Prerequisites: `dictionary_attached` must be available before expansion.  
- Irreversibility: Failed expansion permanently blocks downstream steps.  

**Output**  
`mapped_rows` generated from `source_rows` after store group expansion.
