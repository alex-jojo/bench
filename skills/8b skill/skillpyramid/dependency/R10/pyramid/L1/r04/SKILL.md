---
name: dependency-r10-r04
description: |
  Generate account index with optional group expansion using shared atomic operation
---

### Provisional Skill: Direct Account Index Generation with Group Expansion  
**Purpose**  
Generate an account index using the `index_accounts` tool, with optional group expansion via a reusable atomic operation for consistent workflow structure.

**When to Use**  
When the deliverable requires direct generation of `account_index` from preloaded `base_worksheet` and `dictionary_attached`, with optional group expansion via the shared atomic operation.

**Inputs / Expected Context**  
- A preloaded `base_worksheet` from `starting_stock`  
- A supplied `dictionary_attached` (preloaded in `starting_stock`)  
- Optional grouping key (store, period, or account) for expansion, if required by the deliverable  

**Workflow**  
1. **Inspect Worksheet**: Use `inspect` to verify `base_worksheet` and `dictionary_attached` are available.  
2. **Reuse Group Expansion (Optional)**:  
   [reuse skill: expand-group-and-publish | when: group expansion required | provides: expanded group output]  
   - If the deliverable requires expansion (e.g., `store_expanded`), invoke the shared skill to expand the specified group.  
3. **Generate Account Index**: Apply `index_accounts` to directly produce `account_index` from the preloaded `base_worksheet` and `dictionary_attached`.  
4. **Publish**: Finalize the worksheet with `publish` once `account_index` appears in `available_outputs`.  

**Verification**  
Confirm `account_index` is in `available_outputs` before publishing. Publication succeeds only if the index is valid and no prerequisites are missing for the deliverable.

**Constraints / Guardrails**  
- **Single Index Generation**: This operation is strictly for generating `account_index`. Group expansions must be handled through the shared skill.  
- **No Reusability**: Cannot be applied to workflows requiring intermediate outputs like `mapped_rows` or `store_totals`.  
- **Irreversible**: Publication ends the order; no further processing is allowed after this step.  

**Output**  
The `account_index` output and a finalized worksheet ready for submission.
