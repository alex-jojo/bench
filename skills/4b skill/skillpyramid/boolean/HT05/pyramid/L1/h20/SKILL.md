---
name: HT-ht05-h20
description: |
  **Skill:** Selects Qinglan Hotel when condition a is true, but delegates to train-arrival-hechuan skill when condition b (train arrival) is true.
---

# HT-HT05-H20 (Revised)

## Purpose
Selects Qinglan Hotel when condition a is true, but delegates to train-arrival-hechuan skill when condition b (train arrival) is true.

## When to Use
When condition `a` is true and condition `b` is false. Delegates to train-arrival-hechuan when condition `b` is true.

## Inputs / Expected Context
- Condition a: True (meeting starts before 09:00)
- Condition b: May be true or false
- Other conditions (c, d, e, f) may be true or false

## Workflow
1. Evaluate if condition b (train arrival) is true
   - [reuse skill: train-arrival-hechuan | when: condition b is true | provides: Hechuan Hotel]
2. If condition b is false, evaluate condition a
   - If true, select Qinglan Hotel
   - If false, delegate to other conditions or default

## Verification
- Confirm the lead guest's final intercity leg is a train (train, high-speed train, conventional passenger train) for Hechuan Hotel selection
- Verify the selected hotel matches Qinglan Hotel when condition a is true and condition b is false

## Constraints / Guardrails
- Only applies when condition b is false and condition a is true
- Takes precedence over other conditions (c, d, e, f) when applicable
- Does not conflict with train-arrival-hechuan skill when condition b is true

## Output
Qinglan Hotel (when condition a is true and condition b is false) or Hechuan Hotel (when condition b is true via reuse)
