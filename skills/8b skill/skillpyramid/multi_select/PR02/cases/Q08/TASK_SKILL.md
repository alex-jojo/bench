# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a report with approval or request_changes decision.

## Possible Strategies
1. Determine applicable checks using attribute-based conditions
2. Inspect each applicable check to collect findings and evidence
3. Compile findings into a report
4. Submit report with approval or request_changes based on material consistency

## Retrieved Lessons
- Use attribute-based check conditions to identify applicable checks
- Always inspect checks with unconditional applicability (e.g., Check A)
- Complete all checks even if defects are found
- Apply check-specific conditions:
  - Check F: `onsite_service == "true"` and `supplier_tier == "premium"`
  - Check B: `supplier_tier == "premium"`
  - Check E: `data_access == "personal"`
  - Check D: `settlement_channel == "platform"`
  - Check A: Always applicable

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Call: `inspect("P1", "A")`  
   - Verify: Compare applicant's name with credential  

2. **Check B (Account Ownership)**  
   - Call: `inspect("P1", "B")`  
   - Verify: Compare account owner's entity ID with applicant's  

3. **Check D (Platform Payment Authorization)**  
   - Call: `inspect("P1", "D")`  
   - Verify: Check authorizing entity and signature verification  

4. **Check E (Data Processing Terms)**  
   - Call: `inspect("P1", "E")`  
   - Verify: Confirm purpose limitations, access controls, and deletion terms  

5. **Submit Report**  
   - Call: `submit_report("P1", {  
       "checks": [  
         {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
         {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
         {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
         {"check_id": "E", "finding": "consistent", "evidence_id": "M5"}  
       ],  
       "decision": "approve"  
     })`  

## Cautions
- Assumes attribute-based check conditions are accurate
- Requires accurate attribute values for correct check applicability
- Completes all checks even if defects are found
- Uses fixed policy across all applications
- Inspects checks in any order but must complete all before submission