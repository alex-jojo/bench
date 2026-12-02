---
name: dependency-r08-r16
description: |
  Ensures load_dictionary is completed before map_lines to prevent candidate voiding.
---

### Provisional Skill:  
**Rule:** When using `map_lines`, ensure `load_dictionary` is completed first. Failure to attach the dictionary (via `load_dictionary`) before mapping lines voids the candidate.  

**Applicability:**  
- **Supported:** If `load_dictionary` is performed prior to `map_lines`, the mapping step can proceed without voiding the candidate.  
- **Untested:** The necessity of `expand_account` or `expand_period` for `map_lines` remains unresolved.  

**Observations:**  
- In trajectory **R16**, `map_lines` failed after `index_accounts` but before `load_dictionary`, leading to a void. This confirms `load_dictionary` is explicitly required.  
- The initial missing outputs included `dictionary_attached`, which was never addressed, confirming its critical role as a prerequisite.  

**Workflow Addendum:**  
1. [reuse skill: expand-group | when: expand account | provides: account_expanded]  
2. [reuse skill: expand-group | when: expand period | provides: period_expanded]  
3. [reuse skill: expand-group | when: expand store | provides: store_expanded]  

**Workflow**  
1. **Verify Dictionary Attachment**: Confirm `load_dictionary` has been completed to avoid voiding the candidate.  
2. **Reuse Group Expansion**: [reuse skill: expand-group | when: expand account | provides: account_expanded]  
3. **Proceed with Mapping**: Execute `map_lines` only after ensuring `load_dictionary` and required expansions are complete.  

**Verification**  
- Confirm `dictionary_attached` is present in `available_outputs` before `map_lines`.  
- Ensure no irreversible failures occur during expansion or mapping.  

**Constraints / Guardrails**  
- **Dictionary Dependency**: `load_dictionary` is explicitly required before `map_lines`.  
- **Group Expansion**: Reuse `expand-group` for account, period, or store expansions as needed.  
- **No Redundancy**: This skill does not handle aggregation; it only enforces prerequisites.  

**Output**  
- `dictionary_attached` and expanded group outputs (`account_expanded`, `period_expanded`, `store_expanded`) available for subsequent steps.
