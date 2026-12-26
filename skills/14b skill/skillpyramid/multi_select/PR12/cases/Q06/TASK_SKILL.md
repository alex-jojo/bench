# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using attribute-based check applicability and submit findings.  

## Possible Strategies  
1. **Map checks to attributes**:  
   - **Check A (Entity identity)**: Always required (based on multi-select-pr12-r10).  
   - **Check D (Platform payment authorization)**: Required when `settlement_channel = platform` (current profile: `platform`).  
   - **Check E (Data processing terms)**: Required when `data_access = personal` or `anonymous` (current profile: `none` → **not applicable**).  
   - **Check B (Account ownership)**: Tentatively required when `data_access = personal` (current profile: `none` → **not applicable**).  
   - **Check C (Direct settlement documents)**: Required when `settlement_channel = direct` (current profile: `platform` → **not applicable**).  
   - **Check F (Onsite staff credentials)**: Required when `onsite_service = true` (current profile: `false` → **not applicable**).  

2. **Inspect applicable checks**: Use `inspect(application_id, check_id)` for **A** and **D**.  

3. **Compile findings**: Use `submit_report` with findings from inspections.  

## Retrieved Lessons  
- **multi-select-pr12-r07**: Check E depends on `data_access`, but current profile has `none` → **not applicable**.  
- **multi-select-pr12-r10**: Check A is always required; Check D applies to `platform`.  
- **multi-select-pr12-r18**: Check E is **not** applicable for `data_access = none`.  

## Execution Checklist  
1. **Evaluate attributes**:  
   - `settlement_channel = platform` → **Check D** applies.  
   - `data_access = none` → **Check E, B, C** do **not** apply.  
   - `onsite_service = false` → **Check F** does **not** apply.  
   - **Check A** is always required (per multi-select-pr12-r10).  

2. **Inspect checks**:  
   - Call `inspect("P1", "A")` and `inspect("P1", "D")`.  

3. **Compile findings**:  
   - Use `findings` and `evidence_id` from inspections.  

4. **Submit report**:  
   - Include **only** applicable checks (A, D).  
   - If any finding is defective (e.g., `subject_identity_mismatch` for A or `platform_authorization_invalid` for D), set `decision = "request_changes"`.  
   - Otherwise, `decision = "approve"`.  

## Cautions  
- **Never assume check applicability** based on check names (e.g., "Platform payment authorization" does **not** automatically apply to `platform`).  
- **Always verify attribute-based logic** for each check.  
- **Complete all applicable checks** even if defects are found.  
- Use **exactly 12 tool calls** (including submission).  

Current observations and environment feedback always override this skill.