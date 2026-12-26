---
name: dependency-r06-r17
description: |
  Ensure direct group expansion precedes mapping and aggregation to satisfy deliverables.
---

### Order of Operations for Mapping and Aggregation

**Purpose**  
Guarantee direct group expansion (account, period, or store) is completed before mapping and aggregation to meet deliverable requirements.

**When to Use**  
- When the deliverable requires expanded group outputs (`account_expanded`, `period_expanded`, or `store_expanded`) as prerequisites for mapping or aggregation.  
- When workflows must explicitly expand a single group without intermediate steps.  

**Inputs / Expected Context**  
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached` for account expansion).  
- A specified group type (account, period, or store) to expand.  

**Workflow**  
1. [reuse skill: direct-group-expansion | when: expand group | provides: expanded group output]  
2. Verify the expanded group output (e.g., `account_expanded`) is available in `available_outputs`.  
3. Proceed with `map_lines` to assign reporting lines to original postings.  
4. Apply `aggregate` only after `map_lines` completes to ensure `mapped_rows` is available.  
5. Publish the worksheet when deliverables are satisfied.  

**Verification**  
Confirm the expanded group output (e.g., `account_expanded`) is present in `available_outputs` and matches the required deliverable.  
Validate `mapped_rows` is available before applying `aggregate` to avoid irreversible failures.  

**Constraints / Guardrails**  
- **Single-use processing**: Expansion, mapping, and aggregation tools are single-use. Reapplying them after outputs are available voids the candidate.  
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.  
- **Order dependency**: `map_lines` must precede `aggregate` to avoid voiding the candidate.  

**Output**  
A worksheet with expanded group outputs and mapped/aggregated data, ready for publication.
