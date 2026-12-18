# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting findings with an approval or change request decision.

## Possible Strategies
1. Use attribute-based rules to identify applicable checks
2. Inspect all applicable checks in parallel
3. Aggregate findings and submit a comprehensive report

## Retrieved Lessons
- Check A (Entity identity) is always applicable
- Check D (Platform payment authorization) applies when settlement_channel is platform
- Other checks depend on attributes not met in this application

## Execution Checklist
1. **Inspect Check A**  
   - Call: `inspect("P1", "A")`  
   - Expected finding: `consistent`  
   - Evidence ID: `M1`  

2. **Inspect Check D**  
   - Call: `inspect("P1", "D")`  
   - Expected finding: `consistent`  
   - Evidence ID: `M4`  

3. **Submit Report**  
   - Call: `submit_report("P1", {  
     "checks": [  
       {"check_id": "A", "finding": "consistent", "evidence_id": "M1"},  
       {"check_id": "D", "finding": "consistent", "evidence_id": "M4"}  
     ],  
     "decision": "approve"  
   })`  

## Cautions
- No other checks apply due to attribute mismatches
- Always verify findings against material handles
- Final decision depends on all applicable checks

Current observations and environment feedback always override this skill.