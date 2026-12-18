---
name: dependency-r03-r05
description: |
  Map lines using period expansion via reusable group expansion.
---

### Map Lines with Period Expansion
**Purpose**  
Generate `mapped_rows` by applying period expansion and mapping lines to reporting structures using a reusable group expansion mechanism.

**When to Use**  
Use this skill when `mapped_rows` are required and `period_expanded` is not pre-existing. It assumes a period expansion is needed but does not handle store or account expansions.

**Inputs / Expected Context**  
- Worksheet contains base data and `dictionary_attached` for account operations.  
- No pre-existing `period_expanded`.  

**Workflow**  
1. [reuse skill: expand-group | when: period expansion | provides: period_expanded]  
2. Apply `map_lines` to assign reporting lines using `period_expanded`.  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` execution.  

**Constraints / Guardrails**  
- Relies on `expand-group` for period expansion; does not handle store/account expansions.  
- Requires `dictionary_attached` for account operations.  
- Cannot combine with other expansions or mapping variations.  

**Output**  
The `mapped_rows` output is available for publication or further processing.
