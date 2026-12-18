---
name: dependency-r04-r13
description: |
  Ensure `dictionary_attached` is present before using `expand-group` for period expansion
---

### Provisional Skill: **Prerequisite for `expand-group` (Period)**

**Purpose**  
Guarantee the presence of `dictionary_attached` before invoking `expand-group` for period expansion to prevent irreversible failures.

**When to Use**  
- When the target deliverable requires `period_expanded` via `expand-group`.  
- When `dictionary_attached` is absent after prior steps.  

**Inputs / Expected Context**  
- A worksheet containing the base data and any prerequisite outputs (e.g., `base_worksheet`).  
- The `dictionary_attached` output must be present in `available_outputs`.  

**Workflow**  
1. **Check for `dictionary_attached`**: Verify its presence in `available_outputs` using `inspect`.  
2. **Reuse `expand-group`**: Apply `[reuse skill: expand-group | when: period_expanded | provides: period_expanded]` to expand the period group.  
3. **Publish** the worksheet if the output meets the deliverable criteria.  

**Verification**  
- Confirm `dictionary_attached` is in `available_outputs` before invoking `expand-group`.  
- Ensure `period_expanded` is generated via the `expand-group` workflow.  

**Constraints / Guardrails**  
- **Prerequisite dependency**: `dictionary_attached` is mandatory for period expansion via `expand-group`.  
- **Irreversible failure**: Missing `dictionary_attached` voids the candidate, as observed in trajectory R13.  
- **Single-step requirement**: This check must precede `expand-group` for period groups.  

**Output**  
- The `period_expanded` output from `expand-group`, validated with `dictionary_attached` present.
