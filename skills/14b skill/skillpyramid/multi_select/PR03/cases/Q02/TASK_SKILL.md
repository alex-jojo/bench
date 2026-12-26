# Supplier Application Review Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Review supplier applications using a fixed policy that maps checks (A-F) to profile attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  

## Possible Strategies  
1. **Map checks to attributes**:  
   - **Check A (Entity identity)**: Always inspect (no attribute dependency).  
   - **Check B (Account ownership)**: Always inspect (no attribute dependency).  
   - **Check C (Direct settlement documents)**: Inspect if `settlement_channel == "direct"`.  
   - **Check D (Platform payment authorization)**: Inspect if `settlement_channel == "platform"`.  
   - **Check E (Data processing terms)**: Inspect if `data_access != "none"`.  
   - **Check F (Onsite staff credentials)**: Inspect if `onsite_service == true`.  

2. **Execute inspections** for applicable checks using `inspect(application_id, check_id)`.  

3. **Compile findings** into a report with `submit_report`, including only applicable checks.  

4. **Decision logic**:  
   - Use `approve` if all findings are consistent.  
   - Use `request_changes` if any finding is defective.  

## Retrieved Lessons  
- **multi-select-pr03-r17**: Check C applies for `settlement_channel: direct`; Check E applies for `data_access: anonymous`.  
- **multi-select-pr03-r11**: Check E is required for `data_access: personal`; Check F is skipped for `onsite_service: false`.  
- **multi-select-pr03-r19**: Checks A and B are always inspected regardless of attributes.  

## Execution Checklist  
1. **Identify applicable checks** for the current profile:  
   - `settlement_channel: direct` → **Check C** applies.  
   - `data_access: anonymous` (≠ "none") → **Check E** applies.  
   - `onsite_service: false` → **Check F** does not apply.  
   - **Check A and B** always apply.  
   - `settlement_channel: direct` → **Check D** does not apply.  

2. **Inspect checks A, B, C, E** using `inspect(application_id, check_id)`.  

3. **Record findings and evidence IDs** for each check.  

4. **Submit report** with:  
   - `checks` array containing:  
     - `{check_id: "A", finding: "consistent", evidence_id: "M1"}` (example).  
     - `{check_id: "B", finding: "consistent", evidence_id: "M2"}` (example).  
     - `{check_id: "C", finding: "consistent", evidence_id: "M3"}` (example).  
     - `{check_id: "E", finding: "consistent", evidence_id: "M5"}` (example).  
   - `decision: "approve"` if all findings are consistent; otherwise, `request_changes`.  

## Cautions  
- **Do not assume** check applicability based on check names alone.  
- **Strictly follow** the fixed organizational policy for check requirements.  
- **Use exact check IDs (A-F)** and finding enums from the tool definitions.  
- **Complete all applicable checks** even if a defect is found.  
- **Reserve one call** for final submission.  

Current observations and environment feedback always override this skill.