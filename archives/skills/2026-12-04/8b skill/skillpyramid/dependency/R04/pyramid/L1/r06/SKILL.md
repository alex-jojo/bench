---
name: dependency-r04-r06
description: |
  Assign reporting lines using shared store expansion and dictionary loading
---

### Reporting Line Assignment with Store Expansion

**Purpose**  
Assign reporting lines to original postings by leveraging shared store expansion and dictionary loading operations.

**When to Use**  
Use this skill when the target deliverable is `mapped_rows` and the base worksheet contains `source_rows`. Assumes `account_expanded` and `period_expanded` are already available in `starting_stock`.

**Inputs / Expected Context**  
- Base worksheet must be present in `starting_stock`.  
- `account_expanded` and `period_expanded` must be available in `starting_stock`.  
- `expand-store` must be available for reuse as a prerequisite.

**Workflow**  
1. Execute `index_accounts` to build the account index.  
2. [reuse skill: expand-store | when: index_accounts | provides: store_expanded]  
3. Execute `load_dictionary` to attach the account dictionary.  
4. Execute `map_lines` to assign reporting lines to postings.  
5. Publish the worksheet once `mapped_rows` is available.  

**Verification**  
Confirm `mapped_rows` appears in `available_outputs` after `map_lines` completes. Use `inspect` to validate the output before publication.  

**Constraints / Guardrails**  
- Requires `account_expanded` and `period_expanded` to be pre-expanded in `starting_stock`.  
- Cannot be used if `store_expanded` is required alongside other groupings.  
- Processing is single-use: Reapplying steps voids the candidate.  

**Output**  
The `mapped_rows` output, ready for publication if it matches the deliverable requirement.
