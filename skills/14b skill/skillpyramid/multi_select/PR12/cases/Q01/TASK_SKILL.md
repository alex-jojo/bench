# Supplier Application Review Checks  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Supplier application review and report submission based on profile attributes and inspection findings.  

## Possible Strategies  
1. Identify applicable checks based on the supplier's profile attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. Use the `inspect` function for each applicable check to gather findings and evidence IDs.  
3. Submit a report with all applicable checks and a decision (`approve` or `request_changes`) based on findings.  

## Retrieved Lessons  
- **Check D** applies when `settlement_channel == "platform"` (from R01, R10).  
- **Check E** applies when `data_access != "none"` (from R01, R15).  
- **Check F** applies when `onsite_service == true` (from R15).  
- **Check A** may apply when `supplier_tier == "standard"` (from R18).  
- **Check B** is unresolved but may depend on `data_access` or `supplier_tier` (from R05, R07).  
- **Check C** is unresolved but may depend on `settlement_channel == "direct"` and `settlement_region` (from R18).  

## Execution Checklist  
1. **Determine applicable checks**:  
   - **Check D**: `settlement_channel == "platform"` → **Applicable**.  
   - **Check E**: `data_access == "anonymous"` → **Applicable**.  
   - **Check F**: `onsite_service == true` → **Applicable**.  
   - **Check A**: `supplier_tier == "standard"` → **Applicable** (per R18).  
   - **Check B/C**: No clear attribute dependency → **Uninspected** (budget conservation).  

2. **Inspect applicable checks**:  
   - Call `inspect("P1", "D")` → Evidence ID: `M4`, Finding: `platform_authorization_invalid` (if defective).  
   - Call `inspect("P1", "E")` → Evidence ID: `M5`, Finding: `data_terms_missing` (if defective).  
   - Call `inspect("P1", "F")` → Evidence ID: `M6`, Finding: `onsite_qualification_invalid` (if defective).  
   - Call `inspect("P1", "A")` → Evidence ID: `M1`, Finding: `consistent` (if valid).  

3. **Compile findings**:  
   - If **any** finding is defective (e.g., `platform_authorization_invalid`), set decision to `request_changes`.  
   - If all findings are `consistent`, set decision to `approve`.  

4. **Submit report**:  
   - Use `submit_report("P1", { "checks": [...], "decision": "approve" })` or `request_changes`.  

## Cautions  
- Do not assume checks are required based on check names alone.  
- Always use the policy that checks are Boolean functions of at most two attributes.  
- Ensure all applicable checks are inspected even if a defect is found.  
- Respect the 12-call budget limit (inspect 4 checks + submit = 5 calls used).  

Current observations and environment feedback always override this skill.