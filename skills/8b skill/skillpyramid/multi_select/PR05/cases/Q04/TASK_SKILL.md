# Supplier Application Review Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attributes, inspecting materials, and submitting reports with findings and decisions.

## Possible Strategies
1. Determine applicable checks using attribute combinations from the current application profile
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a structured report
4. Make approval or change request decision based on findings

## Retrieved Lessons
- Use attribute-based rules to determine check applicability
- Always inspect checks that apply regardless of material quality
- Complete all applicable checks even if defects are found
- Use `request_changes` if any findings are defective

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect with application_id=P1 and check_id=A  
   - Verify applicant name matches credential  
   - Evidence ID: M1  

2. **Check C (Direct Settlement Documents)**  
   - Inspect with application_id=P1 and check_id=C  
   - Validate document number, issuer verification, and validity  
   - Evidence ID: M3  

3. **Check E (Data Processing Terms)**  
   - Inspect with application_id=P1 and check_id=E  
   - Confirm purpose limitations, access controls, and deletion terms  
   - Evidence ID: M5  

4. **Check B (Account Ownership)**  
   - Skip (supplier_tier=standard, which may make this inapplicable)  

5. **Check D (Platform Payment Authorization)**  
   - Skip (settlement_channel=direct, which makes this inapplicable)  

6. **Check F (Onsite Staff Credentials)**  
   - Skip (onsite_service=false, which makes this inapplicable)  

After inspecting all applicable checks:
- Call submit_report with findings and evidence IDs from inspections
- Use `request_changes` if any findings are defective (e.g., "direct_settlement_material_invalid")
- Use `approve` if all findings are consistent

## Cautions
- Some checks (B, D) have unresolved dependencies on supplier_tier and settlement_region that may require further testing
- Always complete all applicable checks even if defects are found
- Defective material requires inspection but doesn't invalidate other checks
- Monitor tool_call_budget (12 calls max, including submission)

Current observations and environment feedback always override this skill.