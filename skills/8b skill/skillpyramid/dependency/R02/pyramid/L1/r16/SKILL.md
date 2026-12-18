---
name: dependency-r02-r16
description: |
  Ensure `source_rows` is available for `map_lines` by first establishing foundational dictionary and index operations, which are prerequisites for data mapping workflows.
---

### Provisional Skill: **Dependency on Source Rows for Mapping with Dictionary and Index**

**Purpose**  
Ensure `source_rows` is available for `map_lines` by first establishing foundational dictionary/index operations, which are prerequisites for data mapping workflows.

**When to Use**  
When `map_lines` is required but `source_rows` is missing, and foundational dictionary/index operations are not yet executed.

**Inputs / Expected Context**  
- `starting_stock` must include the supplier's batch.  
- No prior `dictionary_attached` or `account_index` outputs.  

**Workflow**  
1. **Load Dictionary and Index Accounts**:  
   [reuse skill: load-dictionary-and-index-accounts | when: dictionary_missing | provides: dictionary_attached, account_index]  
   *Ensures dictionary and account index are initialized before mapping operations.*  
2. **Verify Source Rows**:  
   Check if `source_rows` exists in `available_outputs`. If missing, fail the candidate (as observed in trajectory R16).  
3. **Map Lines**:  
   Apply `map_lines` to assign reporting lines using `source_rows`.  

**Verification**  
Confirm `dictionary_attached` and `account_index` are present after step 1. Validate `source_rows` availability before proceeding to `map_lines`.  

**Constraints / Guardrails**  
- Requires `starting_stock` to contain the supplier's batch.  
- Fails if `dictionary_attached` or `account_index` are already applied (redundant operations void the candidate).  
- Fails if `source_rows` is still missing after step 2.  

**Output**  
Provides mapped reporting lines via `map_lines`, contingent on `source_rows` availability.
