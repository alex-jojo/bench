# Supplier Application Review Skill

This skill provides a systematic approach to evaluate supplier applications by determining applicable checks based on attribute combinations and submitting a review decision.

## Purpose
Review supplier applications by identifying applicable checks using attribute-based rules, inspecting required evidence, and submitting a decision to approve or request changes.

## Possible Strategies
1. Evaluate applicability of checks using attribute combinations (max 2 attributes per check)
2. Inspect all applicable checks to gather findings and evidence
3. Submit a report with findings and decision based on inspection results

## Retrieved Lessons
- Attribute-based checks require evaluating up to two attributes per check
- Direct settlement (check C) requires verification of documents when channel is direct
- Data access (check E) requires validation of processing terms based on access type
- Onsite service (check F) depends on service type attribute

## Execution Checklist
1. **Determine Applicability**  
   - Check C (Direct settlement documents): settlement_channel is direct ✅  
   - Check E (Data processing terms): data_access is anonymous ✅  
   - Check A (Entity identity): no credential name provided ❌  
   - Check B (Account ownership): no entity ID comparison possible ❌  
   - Check D (Platform authorization): settlement_channel is direct ❌  
   - Check F (Onsite credentials): onsite_service is false ❌  

2. **Inspect Applicable Checks**  
   - Inspect C: Verify document validity, issuer records, and application date  
   - Inspect E: Confirm purpose limitations, access controls, and deletion terms  

3. **Analyze Findings**  
   - If any check has defective material, use request_changes  
   - If all applicable checks pass, submit approve decision  

4. **Submit Report**  
   - Include findings for all inspected checks  
   - Attach evidence IDs from inspections  
   - Make decision based on material validity  

## Cautions
- Some checks (A, B, D, F) may not apply due to missing attribute data
- Ensure all applicable checks are inspected before submission
- Decision depends on material validity, not just attribute matches
- Reserve one call for final submission

Current observations and environment feedback always override this skill.