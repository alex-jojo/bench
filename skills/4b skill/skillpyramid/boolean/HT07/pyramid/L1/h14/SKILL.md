---
name: HT-ht07-h14
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition **b** is true), select **Hechuan Hotel**.  

**Explanation:**  
In the given case, the lead guest's route is a high-speed train (condition **b** is true), which satisfies the first true condition. The other conditions (a, c, d, e, f) are evaluated in order but are false or irrelevant. The correct label **Hechuan Hotel** is assigned based on condition **b** being true.  

**Unresolved Alternatives:**  
- If the final intercity leg is a train but the arrival time is before 22:00 (condition **d** false), the hotel might differ.  
- If the trip covers three nights (condition **c** true), the selection could vary.  
- The mapping of condition **d** (arrival time) to hotels remains untested.  

**Instance-Specific Guidance:**  
Prioritize condition **b** (train) as it directly determines the hotel in this case. Ensure the final intercity leg type is correctly identified to apply this rule.

# HT-ht07-h14 - Train Arrival Hotel Selection

## Purpose
Selects Hechuan Hotel when the lead guest's final intercity leg is a train (condition b is true), following the condition evaluation order.

## When to Use
When condition b (train) is true and no higher-priority conditions override this rule.

## Inputs / Expected Context
- Condition b: Final intercity leg is a train
- Other conditions (a, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: conditions a-f are evaluated | provides: first true condition's hotel or default]
2. If the result of the evaluation is Hechuan Hotel (from condition b being true), select it.
3. If the evaluation returns a different hotel or default, follow the result of the evaluation.

## Verification
- Confirm final intercity leg type is a train
- Ensure condition a is checked first and overrides if true
- Validate hotel selection matches the first true condition or default

## Constraints / Guardrails
- Only applicable when condition b is true and not overridden by condition a
- Preserves original condition evaluation order for conditions b-f
- Does not conflict with other condition-based hotel selections

## Output
"Hechuan Hotel"
