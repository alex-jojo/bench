---
name: dependency-r06-r15
description: |
  Provisional Skill: `map_lines_requires_source_rows` with direct group expansion
---

### Provisional Skill: `map_lines_requires_source_rows` with direct group expansion

**Supported Rule**:  
`map_lines` must be preceded by the availability of `source_rows` in the worksheet. This is achieved by first expanding the required group (account, period, or store) using the `direct-group-expansion` skill, which generates the necessary source data for mapping.

**Applicability**:  
This rule applies when the target deliverable requires `mapped_rows` as an intermediate step (e.g., for aggregation to `store_totals`). The workflow now explicitly includes direct group expansion to ensure `source_rows` are available before invoking `map_lines`.

**Workflow**:  
1. [reuse skill: direct-group-expansion | when: expand group | provides: expanded group]  
   - Expand the required group (account, period, or store) to generate `source_rows` for mapping.  
2. Apply `map_lines` to the worksheet, now guaranteed to have `source_rows` available.  
3. Proceed with subsequent operations (e.g., aggregation) as needed.  

**Inputs / Expected Context**  
- A worksheet containing the base batch and required prerequisites (e.g., `base_worksheet`, `dictionary_attached` for account expansion).  
- A specified group type (account, period, or store) to expand.  

**Verification**  
Confirm the expanded group output (e.g., `account_expanded`, `period_expanded`, `store_expanded`) is present in `available_outputs` and that `map_lines` executes successfully.  

**Constraints / Guardrails**  
- **Single-use processing**: Expanding the group again after the output is available voids the candidate.  
- **Prerequisites**: Ensure the group is not already expanded; expansions are irreversible.  
- **No intermediate steps**: This operation bypasses indexing unless explicitly required by the deliverable.  

**Output**  
The `mapped_rows` intermediate step, enabled by first expanding the required group to generate `source_rows`.
