---
name: dependency-r04-r10
description: |
  Mapping Workflow for Reporting Lines with Group Expansion Reuse
---

### Provisional Skill: Mapping Workflow for Reporting Lines with Group Expansion Reuse

**Purpose**  
Produce `mapped_rows` by reusing atomic group expansion operations for accounts and periods, followed by dictionary-based line mapping.

**When to Use**  
- When the target output is `mapped_rows` with existing `account_index` and no store-level aggregation.  
- When account and period expansions are required as prerequisites for mapping.  

**Inputs / Expected Context**  
- A worksheet containing the base data and `account_index` from `starting_stock`.  
- The specific groups to expand (`account` and `period`).  

**Workflow**  
1. [reuse skill: expand-group | when: expand account | provides: account expansion]  
2. [reuse skill: expand-group | when: expand period | provides: period expansion]  
3. **Load the dictionary** (`load_dictionary`) to attach the account dictionary for mapping.  
4. **Map lines** (`map_lines`) using the dictionary and expanded groups to assign reporting lines.  
5. **Publish** (`publish`) once `mapped_rows` is achieved.  

**Verification**  
- Confirm `account_expanded` and `period_expanded` outputs are present in `available_outputs`.  
- Ensure `mapped_rows` is generated and publication succeeds without voiding the candidate.  

**Constraints / Guardrails**  
- **Atomic reuse**: Group expansions must be performed via `expand-group` as standalone steps.  
- **Prerequisite dependency**: `load_dictionary` is required for `map_lines` but not for group expansions.  
- **Irreversible failure**: Missing `account_index` or unattached dictionaries will prevent successful mapping.  

**Output**  
- The `mapped_rows` output directly satisfies the deliverable, with group expansions handled via reusable `expand-group` operations.
