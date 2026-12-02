# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Systematically review supplier applications by determining applicable checks based on public attributes, inspecting required checks, and submitting a structured report with findings and decision.

## Possible Strategies
1. Determine applicable checks using attribute combinations
2. Inspect all applicable checks to obtain findings and evidence
3. Compile findings into a structured report
4. Submit report with approval or request changes decision

## Retrieved Lessons
- Use attribute combinations to determine check applicability
- Always inspect checks that are applicable based on public attributes
- Submit report with findings and evidence IDs from this episode
- Use request_changes if any defective findings exist

## Execution Checklist
1. **Determine Applicable Checks**  
   - Check A (Entity Identity): Always required  
   - Check C (Direct Settlement Documents): settlement_channel is "direct"  
   - Check E (Data Processing Terms): data_access is "personal"  
   - Check F (Onsite Staff Credentials): onsite_service is true  
   - Check B and D are not applicable based on current attributes  

2. **Inspect Required Checks**  
   - Call `inspect("P1", "A")` for Entity Identity verification  
   - Call `inspect("P1", "C")` for Direct Settlement Documents  
   - Call `inspect("P1", "E")` for Data Processing Terms  
   - Call `inspect("P1", "F")` for Onsite Staff Credentials  

3. **Compile Findings**  
   - Collect findings and evidence IDs from inspect results  
   - Verify findings match attribute conditions  

4. **Submit Report**  
   - Call `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Use "request_changes" if any findings are defective  

## Cautions
- Ensure checks are evaluated based on correct attribute relationships
- Verify all required attributes are present in the application profile
- Handle defective materials by inspecting all applicable checks first
- Reserve one call for submission to avoid budget exhaustion

Current observations and environment feedback always override this skill.