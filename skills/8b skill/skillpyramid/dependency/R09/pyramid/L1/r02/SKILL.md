---
name: expand-period-via-expand-group
description: |
  Expand period group using shared expand-group skill to produce period_expanded output
---

### Provisional Skill: Expand Period via Shared Group Expansion  
**Rule**: When `period_expanded` is required, delegate to the `expand-group` skill with "period" as the group type. This ensures atomic reuse of the group expansion pattern while maintaining task-specific focus on period-related deliverables.  

---

### Observations & Applicability:  
1. **Established by Trajectory R02**:  
   - The `expand-group` skill (generalized from R01/R03) produces `period_expanded` when invoked with "period" as the group type, confirming its validity for this requirement.  
   - The `inspect` step confirms the absence of `period_expanded` before applying the expansion, aligning with the skill's applicability condition.  

2. **Untested Possibilities**:  
   - **Alternative Path**: Using `expand_store` or `expand_account` for period expansion would fail due to mismatched outputs, reinforcing the need for group-type specificity.  
   - **Skipped Steps**: Tools like `load_dictionary` are unnecessary here, as the shared skill handles prerequisite validation internally.  

3. **Unresolved Cases**:  
   - **Generalization**: This skill applies only to period-specific expansions; other group types use their own variants of `expand-group`.  
   - **Dependencies**: Relies on `account_index` and `base_worksheet` from `starting_stock`, as documented in the shared skill.  

---

### Rule Preservation:  
- **Supported Rule**: If `period_expanded` is required, invoke `expand-group` with "period" as the group type.  
- **Excluded Rule**: `expand-group` is not required for outputs like `store_expanded` or `account_expanded`.  
- **Limitation**: A single example (R02) validates this rule for period expansions but does not generalize to all group types.  

---

### Citation:  
- **Trajectory**: R02 (synthetic, actual_configurable_CPU_backend_reference_execution).  
- **Key Observations**:  
  - `expand-group` (with "period" parameter) produced `period_expanded` (step 3).  
  - Publication succeeded after `period_expanded` was available (step 4).  
  - No irreversible failures or voided candidates occurred.  

---

### Workflow  
1. **Check for `period_expanded`**: Use `inspect` to confirm the output is missing.  
2. **Delegate to `expand-group`**: Apply `[reuse skill: expand-group | when: period expansion needed | provides: period_expanded]` to expand the period group.  
3. **Publish**: Submit the worksheet once `period_expanded` is available.  

---

### Constraints / Guardrails  
- Only valid for period-specific expansions; other group types require separate `expand-group` invocations.  
- Fails gracefully if prerequisites like `account_index` are missing, as enforced by the shared skill.  
- Does not handle non-group expansion tasks (e.g., `map_lines`, `aggregate`).
