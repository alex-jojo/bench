# Supplier Application Review Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate supplier applications by determining applicable checks based on attribute combinations, inspecting materials, and submitting findings with a decision.

## Possible Strategies
1. Identify applicable checks using attribute-based rules from retrieved skills
2. Inspect required checks to gather evidence
3. Compile findings and submit report with decision

## Retrieved Lessons
- **Check Applicability Rules**: 
  - Check A (Entity Identity) is always applicable
  - Check D (Platform Payment Authorization) applies when settlement_channel is platform
  - Other checks depend on specific attribute combinations (e.g., premium tier for Check B/F)
- **Policy Constraints**: 
  - Each check depends on at most two attributes
  - Always inspect checks with unconditional applicability (Check A)
  - Complete all checks even if defects are found

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Call: `inspect("P1", "A")`  
   - Applicability: Always required  
   - Verify: Compare applicant's name with credential  

2. **Check D (Platform Payment Authorization)**  
   - Call: `inspect("P1", "D")`  
   - Applicability: settlement_channel == "platform"  
   - Verify: Check authorizing entity and signature verification  

3. **Submit Report**  
   - Call: `submit_report("P1", {checks: [...], decision: "approve/request_changes"})`  
   - Include: All applicable checks with findings and evidence IDs  
   - Decision:  
     - `approve` if all findings are consistent  
     - `request_changes` if any applicable finding is defective  

## Cautions
- Attribute combinations may trigger multiple check requirements
- Policy rules override intuitive assumptions about check necessity
- Ensure checks are evaluated in isolation per policy specifications
- Complete all checks even if defects are found

Current observations and environment feedback always override this skill.