---
name: HT-ht06-h10
description: |
  Selects Qinglan Hotel when the lead guest's intercity leg is a train, delegating condition evaluation to a shared skill
---

# Hotel Selection for Train Intercity Leg

## Purpose
Selects Qinglan Hotel when the lead guest's final intercity leg is a train, delegating condition evaluation to a shared skill.

## When to Use
When determining the required hotel for a business trip where the lead guest arrives via train.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
[reuse skill: condition-evaluation | when: condition b is true | provides: Qinglan Hotel]
The shared condition-evaluation skill handles ordered condition checks. When condition b (train arrival) is true, the evaluation sequence prioritizes this condition, resulting in Qinglan Hotel selection.

## Verification
Confirm the selected hotel matches the first true condition's mapping in the task-specific rules, with Qinglan Hotel selected for train intercity legs.

## Constraints / Guardrails
- Relies on the shared condition-evaluation skill to handle condition order and overrides
- Assumes condition b is evaluated before other conditions in the shared workflow
- The default option is only used when all conditions are false

## Output
Qinglan Hotel when the lead guest's intercity leg is a train (condition b = true)
