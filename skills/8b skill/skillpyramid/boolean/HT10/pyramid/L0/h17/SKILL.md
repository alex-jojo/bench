---
name: HT-ht10-h17
description: |
  Selects Yunbo Hotel when condition b (train arrival) is the first true condition in the evaluation sequence using shared condition-checking logic
---

# Hotel Selection for Train Arrival Conditions

## Purpose
Selects **Yunbo Hotel** when **condition b** (train intercity leg) is the first true condition in the evaluation sequence, using shared condition-checking logic from `condition-order-evaluation`.

## When to Use
When the lead guest arrives via train (condition b is true) and conditions a and c are false, or when condition b is evaluated before other conditions. Delegates condition evaluation to the shared `condition-order-evaluation` skill.

## Inputs / Expected Context
- **Condition b**: True if lead guest arrives via train (conventional or high-speed)
- **Condition a**: False (meeting starts at 09:00, not strictly before)
- **Condition c**: True (3 consecutive nights) but overridden by condition b
- **Default**: Not triggered since condition b is true

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a/b/c need evaluation | provides: first-true-condition]
2. If **condition b** is the first true condition:
   - Select **Yunbo Hotel** as the result
3. If any other condition is first true, follow its respective hotel mapping
4. If all conditions are false, use default hotel selection (d, e, f)

## Verification
Confirm **Yunbo Hotel** is selected when **condition b** is true and evaluated first. Validate that the shared `condition-order-evaluation` logic correctly identifies condition b as the first true condition.

## Constraints / Guardrails
- Only applies when **condition b** is true and evaluated first
- Does not handle hotel mappings for conditions a or c
- Requires proper condition evaluation order from the shared skill

## Output
**Yunbo Hotel** when **condition b** is the first true condition in the evaluation sequence
