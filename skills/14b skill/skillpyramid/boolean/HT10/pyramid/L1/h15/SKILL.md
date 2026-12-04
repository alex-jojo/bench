---
name: HT-ht10-h15
description: |
  **Provisional Skill:**
---

When the lead guest’s stay includes three consecutive nights (c is true) and the hotel arrival is at or after 22:00 on the check-in date (d is true), the correct hotel is determined by evaluating conditions a-f in sequence using the condition-evaluation-logic framework. This skill delegates to the shared logic for ordered condition evaluation and hotel selection.

**Cited Trajectory ID:** H15

# HT-ht10-h15 - Condition-based Hotel Selection (c & d)

## Purpose
Delegate hotel selection for scenarios where conditions c and d are true by leveraging the structured condition-evaluation-logic framework.

## When to Use
When processing trip itineraries where:
- The stay includes three consecutive nights (c is true)
- Hotel arrival is at or after 22:00 on the check-in date (d is true)

## Inputs / Expected Context
- Trip itinerary details (check-in date/time, meeting schedule, travel mode, arrival time, destination visit status, group size)
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f evaluation | provides: hotel selection]
2. Trigger the condition-evaluation-logic framework to evaluate conditions a → b → c → d → e → f in sequence
3. The framework selects the first true condition's mapped hotel or defaults if all conditions are false
4. This skill specifically handles the context where conditions c and d are true but does not enforce hotel selection directly

## Verification
Confirm that the selected hotel aligns with the first true condition in the evaluation sequence (a-f) or the default when all conditions are false. Validate against lower-level skill mappings for condition-to-hotel assignments.

## Constraints / Guardrails
- Conditions must be evaluated in the exact order: a → b → c → d → e → f
- No condition can override a previously evaluated condition
- Default hotel is only used when all conditions are explicitly false
- This skill does not enforce hotel selection directly; it delegates to the framework

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence or the default when all conditions are false.
