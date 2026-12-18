# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Supplier application review framework to determine applicable checks based on attribute combinations, inspect required checks, and submit compliant reports with approval or request_changes decisions.

## Possible Strategies
1. Inspect mandatory checks (A and B) first as they are always required
2. Evaluate conditional checks (C-F) based on attribute combinations
3. Use attribute values to determine check applicability
4. Submit findings after inspecting all applicable checks

## Retrieved Lessons
- Always inspect checks A and B for entity identity and account ownership verification
- Check D applies when settlement_channel is platform
- Check E applies when data_access is personal
- Check F applies when onsite_service is true or supplier_tier is premium
- Complete all applicable checks even if defects are found

## Execution Checklist
1. **Inspect Mandatory Checks**  
   - Call: `inspect("P1", "A")` - Verify entity identity  
   - Call: `inspect("P1", "B")` - Verify account ownership  

2. **Evaluate Conditional Checks**  
   - Since settlement_channel is platform:  
     - Call: `inspect("P1", "D")` - Verify platform payment authorization  
   - Since data_access is personal:  
     - Call: `inspect("P1", "E")` - Verify data processing terms  
   - Since onsite_service is true:  
     - Call: `inspect("P1", "F")` - Verify onsite staff credentials  

3. **Submit Report**  
   - Call: `submit_report("P1", {  
     "checks": [  
       {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
       {"check_id": "B", "finding": "consistent", "evidence_id": "M2"},  
       {"check_id": "D", "finding": "consistent", "evidence_id": "M4"},  
       {"check_id": "E", "finding": "consistent", "evidence_id": "M5"},  
       {"check_id": "F", "finding": "consistent", "evidence_id": "M6"}  
     ],  
     "decision": "approve"  
   })`  

## Cautions
- Always complete all applicable checks even if defects are found
- Do not assume check requirements based on names alone
- Ensure correct attribute pairings for each check
- Defective findings in conditional checks require request_changes but do not invalidate mandatory checks
- Use the exact check_id values from the application's material_handles
Current observations and environment feedback always override this skill.