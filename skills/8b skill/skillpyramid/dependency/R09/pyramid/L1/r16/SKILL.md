---
name: dependency-r09-r16
description: |
  Ensure dictionary is loaded before group expansion to prevent candidate void
---

### Skill: Load Dictionary Before Group Expansion  
**Rule**: Call `load_dictionary` before `expand-group` to avoid candidate voids. This is required when `dictionary_attached` is a prerequisite for group expansion operations.  

**Applicability**: Valid when workflows require group expansion (via `expand-group`) and the `dictionary_attached` prerequisite is missing.  

**Workflow**:  
1. Confirm the worksheet lacks `dictionary_attached` via `inspect`.  
2. Execute `load_dictionary` to attach the account dictionary.  
3. Proceed to `expand-group` after ensuring `dictionary_attached` is present.  

**Verification**:  
- Check that `dictionary_attached` exists before `expand-group` is called.  
- Confirm no candidate void occurs during `expand-group` execution.  

**Constraints / Guardrails**:  
- Only applicable when `expand-group` is a required downstream operation.  
- Does not handle dependencies between `expand-group` and other tools like `index_accounts`.  

**Output**:  
- `dictionary_attached` attached to the worksheet.  
- `expand-group` executed with prerequisite satisfied.  

[reuse skill: expand-group | when: group expansion needed | provides: group expansion]
