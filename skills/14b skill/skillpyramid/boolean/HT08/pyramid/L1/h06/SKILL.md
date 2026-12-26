---
name: HT-ht08-h06
description: |
  **Provisional Skill for Instance H06** with condition a evaluation reuse
---

# Provisional Skill for Instance H06

## Purpose
Select Songting Hotel when three consecutive nights (c = true) and lead guest has visited before (e = false), using condition a evaluation via reuse

## When to Use
When three consecutive nights are booked (c = true) and the lead guest is not a first-time visitor (e = false)

## Inputs / Expected Context
- Scheduled check-in date
- Meeting start time (local to destination)
- Confirmation that e = false (lead guest has visited before)

## Workflow
1. Confirm three consecutive nights (c = true) are booked
2. [reuse skill: evaluate-condition-a-check | when: check-in date and meeting time known | provides: condition a boolean result]
3. If condition a is false (meeting not before 09:00), prioritize Songting Hotel as default
4. Verify no conflicting conditions (d = false, b = false, f = true) override this selection

## Verification
Check that condition a evaluation uses local time at destination and returns false, confirming Songting Hotel selection per c = true and e = false

## Constraints / Guardrails
- Requires explicit confirmation of e = false (not first visit)
- Depends on evaluate-condition-a-check returning false for condition a
- Does not account for other conditions (d, b, f) in this specific scenario

## Output
Songting Hotel selection decision based on c = true, e = false, and condition a evaluation
