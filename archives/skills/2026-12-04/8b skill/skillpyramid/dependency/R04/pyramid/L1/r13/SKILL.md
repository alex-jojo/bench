---
name: dependency-r04-r13
description: |
  Ensure store expansion before period expansion
---

### Ensure Store Expansion Before Period Expansion

**Purpose**  
Guarantee that the store group is expanded (`store_expanded`) prior to attempting period expansion (`expand_period`), as `store_expanded` is a foundational prerequisite for subsequent operations.

**When to Use**  
Use this skill when the workflow requires `expand_period` but lacks `store_expanded`. It ensures `store_expanded` is available through a direct reuse of `expand-store`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- No explicit `store_expanded` output in `available_outputs`.  

**Workflow**  
1. [reuse skill: expand-store | when: store expansion needed | provides: store_expanded]  
2. Verify `store_expanded` is available via `inspect` before proceeding to `expand_period`.  

**Verification**  
Confirm `store_expanded` appears in `available_outputs` after `expand-store` is applied. Use `inspect` to validate the output before attempting `expand_period`.  

**Constraints / Guardrails**  
- Processing is single-use: Reapplying `expand-store` voids the candidate.  
- Requires `starting_stock` to contain the base worksheet.  
- Cannot be used if other grouping expansions (e.g., `account_expanded`, `period_expanded`) are required alongside `store_expanded`.  

**Output**  
The `store_expanded` output, ensuring prerequisites for `expand_period` are met.
