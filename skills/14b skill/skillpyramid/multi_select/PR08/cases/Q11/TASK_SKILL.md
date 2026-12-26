# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review based on settlement, data access, and tier attributes.  

## Possible Strategies  
1. Determine applicable checks based on public attributes (`settlement_channel`, `settlement_region`, `data_access`, `supplier_tier`, `onsite_service`).  
2. Execute `inspect` calls for each applicable check.  
3. Compile findings and evidence IDs from inspections.  
4. Submit a report with `approve` or `request_changes` based on findings.  

## Retrieved Lessons  
- **multi-select-pr08-r15**:  
  - Check A applies when `supplier_tier = standard`.  
  - Check B applies when `settlement_region = overseas`.  
  - Check D applies when `settlement_channel = platform`.  
  - Check E does not apply when `data_access = none`.  
- **multi-select-pr08-r04**:  
  - Check B applies when `data_access = none`.  
  - Check E applies when `data_access = anonymous` or `personal`.  
  - Check C applies when `settlement_channel = direct`.  
- **multi-select-pr08-r14**:  
  - Check C applies when `settlement_channel = direct`.  
  - Check F applies when `onsite_service = true`.  

## Execution Checklist  
1. **Identify applicable checks based on current attributes**:  
   - `supplier_tier = standard` → **Check A** (Entity identity).  
   - `settlement_region = overseas` → **Check B** (Account ownership).  
   - `settlement_channel = direct` → **Check C** (Direct settlement documents).  
   - `data_access = anonymous` → **Check E** (Data processing terms).  
   - `onsite_service = false` → Skip **Check F**.  
   - `settlement_channel ≠ platform` → Skip **Check D**.  

2. **Inspect applicable checks**:  
   - Call `inspect(application_id, "A")` for Check A.  
   - Call `inspect(application_id, "B")` for Check B.  
   - Call `inspect(application_id, "C")` for Check C.  
   - Call `inspect(application_id, "E")` for Check E.  

3. **Compile findings**:  
   - Use returned `finding` and `evidence_id` from each inspection.  
   - If any finding is defective (e.g., `data_terms_missing`, `direct_settlement_material_invalid`), prepare to submit `request_changes`.  

4. **Submit report**:  
   - Include all applicable checks (A, B, C, E) with their findings and evidence IDs.  
   - Use `decision: "approve"` if all findings are consistent.  
   - Use `decision: "request_changes"` if any finding is defective.  

## Cautions  
- **Do not assume check applicability** based solely on check names (e.g., Check E applies for `data_access = anonymous`, not just `personal`).  
- **Always validate against public attributes** (`settlement_channel`, `data_access`, etc.) to determine applicability.  
- **Complete inspections** for all applicable checks even if defects are found.  
- **Avoid assumptions** about unresolved conditions (e.g., Check B’s applicability for `data_access = anonymous`).  

Current observations and environment feedback always override this skill.