---
name: HT-ht10-h10
description: |
  Determine hotel selection based on trip conditions using shared evaluation logic
---

# Hotel Selection with Condition Prioritization

## Purpose
Select the appropriate hotel by evaluating trip conditions through a standardized condition-checking process and applying task-specific hotel mappings.

## When to Use
When determining a hotel for a business trip with conditions about meetings, arrival methods, stay duration, and group size.

## Inputs / Expected Context
- Conditions a (early meeting), b (train arrival), c (three nights)
- Conditions d (arrival time), e (first visit), f (group size)
- Hotel options: Songting, Yunbo, Qinglan, Hechuan

## Workflow
[reuse skill: condition-order-evaluation | when: conditions a/b/c are evaluated | provides: first-true-condition selection]
1. If condition **a** is true (meeting before 09:00), select **Yunbo Hotel** (Hechuan is excluded per feedback).
2. If **d** (arrival ≥22:00) or **e** (first visit) applies, and **a** is false, check **b** (train arrival). If true, select **Qinglan Hotel**.
3. If **b** is false, check **c** (three consecutive nights). If true, select **Songting Hotel**.
4. If all a/b/c are false, use default logic: If **f** (group ≥2), select **Hechuan Hotel**; otherwise, select **Yunbo Hotel**.

## Verification
Confirm the first true condition in the sequence (a → b → c) and validate hotel selection against the shared evaluation logic and task-specific mappings.

## Constraints / Guardrails
- Must follow a > b > c condition order
- Hechuan Hotel is excluded for condition a based on feedback
- Default selection only applies when a/b/c are all false
- Group size (f) determines default hotel when no conditions apply

## Output
The hotel selected based on the first true condition (a, b, or c) or default logic when all are false
