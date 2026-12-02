---
name: dependency-r07-r10
description: |
  Reporting-line assignment workflow dependent on group expansion and indexing prerequisites
---

### Provisional Skill: Reporting-Line Assignment Workflow with Reuse  
**Supported Rules**  
1. **Dependency Chain**: [reuse skill: group-expansion-indexing-prerequisites | when: group expansion prerequisites | provides: expanded groups and account index] must complete before `map_lines` can execute. This ensures `period_expanded`, `account_expanded`, `store_expanded`, and `account_index` are available for source row mapping.  
2. **Publication Trigger**: `publish` is valid only after `mapped_rows` is generated, confirmed by `task_success` and `publication_accepted` status.  
3. **Single-Use Constraints**: Once prerequisites are reused, their outputs (`period_expanded`, `account_expanded`, etc.) are consumed and cannot be reapplied.  

**Applicability**  
- **Valid in**: Workflows requiring `mapped_rows` with starting_stock containing `base_worksheet`, `period_expanded`, and `dictionary_attached`.  
- **Rules Out**: Omitting the reused skill’s outputs (e.g., `account_index`) prevents `map_lines` from accessing source rows.  

**Unresolved Cases**  
- **Alternative Paths**: Redundant `period_expanded` expansion exists in starting_stock but is optional for other workflows.  
- **Work Unit Limits**: Insufficient work units (<3) could fail `map_lines` or `publish`, but this is not observed in the trajectory.  

**Citation**: Trajectory R10 (synthetic) validates this workflow’s efficacy for `mapped_rows` publication.  

### Purpose  
Assign reporting lines to original postings after completing group expansion and account indexing prerequisites.  

### When to Use  
When `mapped_rows` is the target deliverable and `base_worksheet`, `period_expanded`, and `dictionary_attached` are present in starting_stock.  

### Inputs / Expected Context  
- `base_worksheet` with supplier batch  
- `period_expanded`, `account_expanded`, `store_expanded`, and `account_index` from reused prerequisites  
- `dictionary_attached` for account mapping  

### Workflow  
1. Execute [reuse skill: group-expansion-indexing-prerequisites | when: group expansion prerequisites | provides: expanded groups and account index] to ensure prerequisite outputs.  
2. Apply `map_lines` to assign reporting lines to source rows using `account_index` and `dictionary_attached`.  
3. Validate `mapped_rows` generation via `inspect` before `publish`.  

### Verification  
Confirm `mapped_rows` appears in `available_outputs` and `task_success` status is active before invoking `publish`.  

### Constraints / Guardrails  
- Requires successful completion of group-expansion-indexing-prerequisites before proceeding.  
- Cannot reuse expanded groups or `account_index` after they are consumed.  
- Minimum 3 work units required for `map_lines` and `publish`.  
- Failure to complete prerequisites voids the candidate.  

### Output  
Provides `mapped_rows` as the deliverable for reporting-line assignment workflows.
