# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by applying attribute-based check rules to determine applicable verification criteria, inspect material evidence, and generate a decision based on findings.

## Possible Strategies
1. Identify applicable checks using attribute relationships
2. Inspect required evidence for each applicable check
3. Document findings and evidence IDs
4. Submit comprehensive review report with decision

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check F (Onsite Staff Credentials) applies when `onsite_service == "true"` and `supplier_tier == "premium"`
  - Check B (Account Ownership) applies when `supplier_tier == "premium"`
  - Check E (Data Processing Terms) applies when `data_access == "personal"`
  - Check C (Direct Settlement Documents) applies when `settlement_channel == "direct"`
  - Check D (Platform Payment Authorization) applies when `settlement_channel == "platform"`
  - Check A (Entity Identity) is always applicable

## Execution Checklist
1. **Inspect Check A (Entity Identity)**  
   - Call: `inspect("P1", "A")`  
   - Verify: Applicant's name matches credential  
   - Finding: `consistent` or `subject_identity_mismatch`  
   - Evidence ID: From inspection result  

2. **Inspect Check C (Direct Settlement Documents)**  
   - Call: `inspect("P1", "C")`  
   - Verify: Document number, issuer verification, and validity on application date  
   - Finding: `consistent` or `direct_settlement_material_invalid`  
   - Evidence ID: From inspection result  

3. **Inspect Check E (Data Processing Terms)**  
   - Call: `inspect("P1", "E")`  
   - Verify: Purpose limitations, access controls, and deletion terms are present  
   - Finding: `consistent` or `data_terms_missing`  
   - Evidence ID: From inspection result  

4. **Submit Report**  
   - Call: `submit_report("P1", {checks: [...], decision: "approve" or "request_changes"})`  
   - Include: All applicable checks with findings and evidence IDs  
   - Decision:  
     - `approve` if all findings are consistent  
     - `request_changes` if any applicable finding is defective  

## Cautions
- **Attribute Dependencies**: 
  - `onsite_service: false` excludes Check F  
  - `supplier_tier: standard` excludes Check B  
  - `data_access: personal` requires Check E  
  - `settlement_channel: direct` requires Check C  
- **Unconditional Check**: Check A is always required  
- **Defect Handling**: Complete all checks even if defects are found  
- **Tool Limitations**: 12 calls available for inspections and submission  

Current observations and environment feedback always override this skill.