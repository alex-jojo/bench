---
name: HT-ht08-h16
description: |
  Select Qinglan Hotel if lead guest arrives by train after 22:00 on check-in date and has meeting the next morning before 09:00
---

# Train Arrival with Early Meeting Hotel Rule

## Purpose
Select Qinglan Hotel when lead guest arrives by train (condition b) after 22:00 on check-in date (condition d) and has a meeting the next morning before 09:00 (condition a), overriding default Hechuan Hotel selection. This rule delegates condition a evaluation to the shared skill.

## When to Use
When lead guest arrives by train (condition b) after 22:00 on check-in date (condition d) and has a meeting the next morning before 09:00 (condition a).

## Inputs / Expected Context
- Lead guest's final intercity leg arrival time (train)
- Scheduled check-in date
- Meeting start time (local to destination)

## Workflow
1. Confirm arrival by train after 22:00 on check-in date using local time
2. [reuse skill: evaluate-condition-a-check | when: meeting time check | provides: condition a result]
3. If both condition b (train arrival) and condition a (meeting before 09:00) are true, select Qinglan Hotel
4. If conditions conflict or are unclear, default to Hechuan Hotel

## Verification
Check that:
- Train arrival after 22:00 is validated using local time
- Condition a evaluation uses the evaluate-condition-a-check skill
- Qinglan Hotel is selected when all criteria are met

## Constraints / Guardrails
- Only applies to train arrivals (not flights/coaches)
- Requires explicit verification of both condition b and condition a
- Historical submission H16 shows potential ambiguity in condition mapping

## Output
Hotel selection decision (Qinglan Hotel if criteria met, otherwise Hechuan Hotel)
