---
name: HT-ht04-h14
description: |
  **Skill:** Delegates hotel selection to condition evaluation logic when condition **b** (train intercity leg) is true. The correct hotel is determined via shared condition-checking process.
---

# Hotel Selection for Train Intercity Leg

## Purpose
Delegates hotel selection to a shared condition-evaluation system when condition **b** (train arrival) is true, ensuring consistent application of priority rules.

## When to Use
- When the final intercity leg is a train (not flight/coach)
- When hotel selection depends on priority conditions (a-f)
- When the lead guest arrives via train and requires condition-based hotel assignment

## Inputs / Expected Context
- Condition b: Final intercity leg is train (true)
- Condition evaluation logic from shared skill
- Hotel options: Songting, Yunbo, Hechuan, Qinglan

## Workflow
1. Check if condition **b** is true (train intercity leg)
2. [reuse skill: condition-evaluation-hotel-selection | when: b is true | provides: hotel selection based on priority conditions]
3. The shared skill evaluates conditions a-f in order and applies the first true condition's rule
4. If all conditions are false, the default hotel (fourth option) is selected

## Verification
- Confirm the reuse reference is correctly applied when condition **b** is true
- Validate that the shared skill's condition evaluation logic is used
- Check that the hotel selection follows the priority condition rules

## Constraints / Guardrails
- Condition **b** must be true for this skill to apply
- The shared skill's evaluation order (a-f) must remain unchanged
- Hechuan Hotel exclusion is handled via the shared logic, not local rules
- No conditions can override the evaluation order

## Output
- Hotel contract determined by shared condition-evaluation logic
- Default hotel if all conditions are false
