# Onboarding Section Selector

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Conditional multi-select of onboarding sections based on employee profile facts

## Possible Strategies
1. Always include "a" (Appointment) and "b" (Onboarding contact) as they were rewarded without conditional checks in multiple trajectories
2. Add "e" (Relocation support) when both `cross_city_move` and `support_requested` are true
3. Exclude sections not explicitly tied to the five facts (e.g., "x" and "y" unless policy mandates them)
4. Verify each catalog entry against the policy's requirement criteria

## Retrieved Lessons
- From multi-select-ol09-r14: "e" (Relocation support) is conditionally required when `cross_city_move` is true, even if `support_requested` is also true
- From multi-select-ol09-r15: "a" and "b" are consistently required in all cases, while "e" is required when `support_requested` is true
- From multi-select-ol09-r07: "a", "b", and "y" were required when both `cross_city_move` and `support_requested` were true

## Execution Checklist
1. Confirm "a" (Appointment) is always required
2. Confirm "b" (Onboarding contact) is always required
3. Check if "e" (Relocation support) is required: 
   - If `cross_city_move` is true AND `support_requested` is true → include "e"
4. Exclude "x" (Referral award) and "y" (Anniversary benefit) unless explicitly required by policy (no evidence here)
5. Verify no other sections are conditionally required based on the five facts

## Cautions
- Do not assume sections are required based on name matching alone
- "x" and "y" should only be included if explicitly required by policy, not inferred from fact names
- Always verify conditional requirements against the policy, not just observed patterns
- Ensure no duplicates or omissions in the final draft

Current observations and environment feedback always override this skill.