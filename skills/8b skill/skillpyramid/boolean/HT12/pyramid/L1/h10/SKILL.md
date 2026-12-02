---
name: HT-ht12-h10
description: |
  Excludes Hechuan Hotel when both a and b conditions are satisfied
---

[reuse skill: condition-priority-enforcement | when: conditions a, b, c are evaluated | provides: priority-based condition checking]  
When both condition a (meeting before 09:00 on check-in day after) and condition b (train intercity leg) are true, the correct hotel is not Hechuan Hotel. This is supported by observation H10, where both a and b were true, but Hechuan was incorrect. The evidence rules out Hechuan in this scenario, though alternative explanations (e.g., different condition mappings) remain possible.  

**Instance-Specific Guidance:**  
- After evaluating conditions a → b → c via the priority enforcement skill, apply this rule: if both a and b are true, exclude Hechuan Hotel.  
- Unresolved: The exact mapping of conditions to hotels (e.g., which condition corresponds to which hotel) requires further data.

## Purpose
Applies a specific exclusion rule for Hechuan Hotel when both a and b conditions are satisfied, leveraging priority-based condition evaluation.

## When to Use
When determining hotel selection after verifying condition priorities with the condition-priority-enforcement skill.

## Inputs / Expected Context
- Condition a (meeting before 09:00 on check-in day after)
- Condition b (train intercity leg)
- Condition evaluation result from condition-priority-enforcement

## Workflow
1. Reuse condition-priority-enforcement to determine which of a, b, or c is met first
2. If both condition a and condition b are true, exclude Hechuan Hotel from consideration
3. Proceed with hotel selection based on remaining conditions or default

## Verification
Confirm Hechuan Hotel is excluded when both a and b conditions are true, while maintaining priority-based decision flow.

## Constraints / Guardrails
- Only applies when both a and b conditions are explicitly true
- Requires prior condition-priority-enforcement evaluation
- Does not override other exclusion rules
