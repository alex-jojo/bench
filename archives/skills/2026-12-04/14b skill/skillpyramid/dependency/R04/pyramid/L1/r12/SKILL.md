---
name: dependency-r04-r12
description: |
  Provisional Skill: **Prerequisite Validation for Dictionary Attachment**
---

### Provisional Skill: **Prerequisite Validation for Dictionary Attachment**

**Supported Rule:**  
The `load_dictionary` operation must be preceded by the completion of `index_accounts` or equivalent account linkage processing to avoid voiding the candidate. This is inferred from the failure in trajectory **R12**, where `load_dictionary` was applied immediately after expansions (`expand_account`, `expand_period`) but before any account indexing, leading to irreversible voiding.

**Applicability:**  
- **Established Conditions:**  
  - Attempting `load_dictionary` without prior account linkage (e.g., `index_accounts`) results in task failure (observed in R12).  
  - The `dictionary_attached` output is required for task success but was never generated in this trajectory.  

- **Untested Possibilities:**  
  - If `index_accounts` were executed before `load_dictionary`, the dictionary attachment might succeed (alternative explanation not ruled out by evidence).  
  - Other prerequisites (e.g., `account_expanded` or `period_expanded`) may or may not interact with `load_dictionary` in ways not observed here.  

**Unresolved Cases:**  
- The exact sequence of prerequisites for `load_dictionary` is not fully specified by the evidence.  
- No alternative path to `dictionary_attached` was tested in this trajectory.  

**Preserved Alternatives:**  
- The failure in R12 could theoretically stem from a missing dictionary file (not the process flow), though the task context implies the dictionary is supplied.  
- Other tools (e.g., `aggregate`, `map_lines`) were not tested in this case and may not directly impact dictionary attachment.  

**Trajectory Reference:**  
- **R12** demonstrates that `load_dictionary` cannot be applied in isolation without prior account linkage processing.

## Workflow
1. Identify whether the deliverable requires `dictionary_attached` as an output.
2. [reuse skill: expand-group-for-output-materialization | when: group expansion required | provides: group-expanded output]  
3. Confirm that `index_accounts` or equivalent account linkage processing has been completed before invoking `load_dictionary`.
4. Proceed with `load_dictionary` only after prerequisite account linkage is validated.  

## Constraints / Guardrails
- This operation is void if `load_dictionary` is applied without prior account linkage (e.g., `index_accounts`).
- Group expansions (e.g., `expand_account`) must be materialized via the `expand-group-for-output-materialization` skill before proceeding to dictionary attachment.
