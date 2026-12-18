---
name: dependency-r03-r16
description: |
  Ensure `map_lines` succeeds by reusing `expand-group` for period expansion, then proceeding to `aggregate` for `store_totals`
---

### Provisional Skill: Critical Dependency on `map_lines` Success with Group Expansion

**Purpose**  
Ensure `map_lines` succeeds by reusing `expand-group` for period expansion, then proceeding to `aggregate` for `store_totals`.

**When to Use**  
Use this skill when `map_lines` is critical for producing `mapped_rows`, and period expansion must occur before mapping. Requires `load_dictionary` and prior `account_expanded`/`store_expanded` from other workflows.

**Inputs / Expected Context**  
- `base_worksheet` and `dictionary_attached` must be present.  
- `account_expanded` and `store_expanded` must be available from prior steps.  
- `expand-group` must be applied to expand the period group (output: `period_expanded`).  

**Workflow**  
1. [reuse skill: expand-group | when: expand period group | provides: period_expanded]  
2. Verify `period_expanded` is in `available_outputs`.  
3. Execute `map_lines` to produce `mapped_rows` (prerequisite for `aggregate`).  
4. If `map_lines` fails, void candidate and end order.  
5. If successful, proceed to `aggregate` for `store_totals`.  

**Verification**  
Confirm `period_expanded` is available post-expansion and `mapped_rows` is produced before `aggregate`.  

**Constraints / Guardrails**  
- Fails irreversibly if `map_lines` fails, even with valid prerequisites.  
- Cannot handle multiple group expansions or non-period group workflows.  
- Assumes `account_expanded` and `store_expanded` are already present from other skills.  

**Output**  
`store_totals` if `map_lines` succeeds; otherwise, no output.
