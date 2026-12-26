# Supplier Application Review Checker  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications by determining applicable checks based on attributes like settlement_channel, data_access, and supplier_tier, then submitting a report with findings.  

## Possible Strategies  
1. **Attribute-based check selection**:  
   - Use `settlement_channel` to determine **Check C** (direct) or **Check D** (platform).  
   - Use `data_access` to determine **Check E** (personal).  
   - Use `onsite_service` to determine **Check F** (true).  
   - **Check A** and **Check B** have unresolved conditions and are not inspected unless explicitly required by policy.  

2. **Inspect and compile findings**:  
   - For each applicable check, call `inspect(application_id, check_id)` and record `finding` and `evidence_id`.  

3. **Submit report**:  
   - If any applicable check has a defective finding (e.g., `platform_authorization_invalid`, `data_terms_missing`), set decision to `request_changes`.  
   - Otherwise, set decision to `approve`.  

## Retrieved Lessons  
- **multi-select-pr06-r17** confirms:  
  - **Check D** applies when `settlement_channel == "platform"`.  
  - **Check E** applies when `data_access == "personal"`.  
  - **Check F** does not apply when `onsite_service == false`.  
- **multi-select-pr06-r01** notes **Check A** and **Check B** lack clear attribute dependencies and are tentatively not required here.  

## Execution Checklist  
1. **Identify attributes**:  
   - `settlement_channel` = platform  
   - `data_access` = personal  
   - `onsite_service` = false  

2. **Select applicable checks**:  
   - **Check D** (`settlement_channel == platform`)  
   - **Check E** (`data_access == personal`)  

3. **Inspect checks**:  
   - Call `inspect("P1", "D")` and `inspect("P1", "E")`.  

4. **Compile report**:  
   - Include findings and evidence IDs from successful inspections.  
   - Set decision to `approve` if all findings are consistent; otherwise, `request_changes`.  

## Cautions  
- **Check A** and **Check B** may require inspection in other cases but are not triggered by current attributes.  
- Ensure `evidence_id` matches the inspection result for each check.  
- Do not assume checks apply based on names (e.g., "platform" in Check D is a condition, not a guarantee).  

Current observations and environment feedback always override this skill.