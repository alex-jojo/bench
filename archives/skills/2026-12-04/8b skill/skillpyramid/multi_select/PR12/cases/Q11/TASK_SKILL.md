# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting relevant checks, and submitting a structured report with findings and decision.

## Possible Strategies
1. Evaluate applicability of checks A-F based on attribute combinations
2. Inspect applicable checks in the following order: A, B, C, E
3. Use findings from inspections to determine approval or request_changes
4. Complete all applicable checks even if defects are found

## Retrieved Lessons
- From multi-select-pr12-r14: Check C applies when settlement_channel is direct (regardless of region), Check E applies when data_access is not none
- From supplier-application-check-applicability-schema: Checks depend on at most two attributes, always inspect A and B
- From multi-select-pr12-r07: Check B applies when settlement_channel is direct

## Execution Checklist
1. **Check A (Entity identity)**  
   - Inspect using `inspect("P1", "A")`  
   - Always required (no attribute dependency)  
   - Evidence ID: M1  

2. **Check B (Account ownership)**  
   - Inspect using `inspect("P1", "B")`  
   - Required when supplier_tier is standard  
   - Evidence ID: M2  

3. **Check C (Direct settlement documents)**  
   - Inspect using `inspect("P1", "C")`  
   - Required when settlement_channel is direct  
   - Evidence ID: M3  

4. **Check E (Data processing terms)**  
   - Inspect using `inspect("P1", "E")`  
   - Required when data_access is anonymous  
   - Evidence ID: M5  

5. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Reserve one call for submission  
   - Include findings and evidence IDs from inspections  

## Cautions
- Ensure checks are applied based on exactly two attributes as per policy
- Do not inspect inapplicable checks (e.g., D and F in this case)
- Monitor tool_call_budget (12 calls max)
- Complete all applicable checks even after finding defects
- Use "request_changes" if any applicable finding is defective

Current observations and environment feedback always override this skill.