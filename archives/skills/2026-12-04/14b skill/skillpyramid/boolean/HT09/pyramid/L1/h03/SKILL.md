---
name: HT-ht09-h03
description: |
  **Skill:** Evaluate conditions and select hotel based on lead guest's first visit and train arrival
---

# Evaluate Conditions for Hotel Selection (HT-ht09-h03)

## Purpose
Rule out Songting Hotel when conditions a, b, and e are all true by delegating to the shared hotel selection logic

## When to Use
When the lead guest's first visit (e) and they arrive via train (b), but the meeting starts before 09:00 (a)

## Inputs / Expected Context
- Business trip itinerary with conditions a-f evaluated
- Lead guest's first visit status (e)
- Arrival mode (b)
- Meeting start time (a)

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: conditions a-f | provides: hotel selection]
2. Verify that the evaluation process correctly identifies the first true condition
3. Confirm that Songting Hotel is excluded when conditions a, b, and e are all true

## Verification
- Confirm that the shared evaluation logic was triggered
- Verify that the first true condition was correctly identified
- Ensure Songting Hotel is excluded when a, b, and e are true

## Constraints / Guardrails
- Must use the shared evaluation logic for hotel selection
- Cannot hardcode hotel mappings in this skill
- Must rely on the shared skill's condition-hotel mappings

## Output
Hotel selection result that excludes Songting Hotel when conditions a, b, and e are all true
