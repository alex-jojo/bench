# Supplier Application Review Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Review supplier applications by determining applicable checks based on attribute combinations, inspecting required checks, and submitting a decision based on material consistency.

## Possible Strategies
1. Identify applicable checks using attribute combinations
2. Inspect all applicable checks to gather findings and evidence
3. Compile findings into a report with decision
4. Submit report with findings and evidence IDs

## Retrieved Lessons
- Always inspect Check A (Entity Identity)
- Inspect Check B (Account Ownership) for all applications
- Inspect Check D (Platform Payment Authorization) when settlement_channel is platform
- Inspect Check E (Data Processing Terms) when data_access is not none
- Skip checks not applicable based on attribute values

## Execution Checklist
1. **Check A (Entity Identity)**  
   - Inspect using `inspect("P1","A")`  
   - Required for all applications  

2. **Check B (Account Ownership)**  
   - Inspect using `inspect("P1","B")`  
   - Required for all applications  

3. **Check D (Platform Payment Authorization)**  
   - Inspect using `inspect("P1","D")`  
   - Required when settlement_channel is platform  

4. **Check E (Data Processing Terms)**  
   - Inspect using `inspect("P1","E")`  
   - Required when data_access is personal  

5. **Submit Report**  
   - Use findings from inspections  
   - Decision: approve if all applicable checks pass  

## Cautions
- Always verify check applicability based on attribute combinations
- Do not assume requirements based on check names
- Fixed policy applies across all applications
- Ensure all applicable checks are inspected before submission

Current observations and environment feedback always override this skill.