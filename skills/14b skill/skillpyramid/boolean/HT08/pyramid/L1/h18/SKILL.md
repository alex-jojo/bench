---
name: HT-ht08-h18
description: |
  Determine required hotel when lead guest arrives at or after 22:00 on check-in date (d = true), avoiding Qinglan Hotel
---

# Hotel Selection for Late Check-In Arrivals

## Purpose
Select the appropriate hotel when the lead guest arrives at or after 22:00 on the check-in date, ensuring Qinglan Hotel is excluded

## When to Use
When the lead guest's arrival time meets condition d (arrival at or after 22:00 on check-in date)

## Inputs / Expected Context
- Lead guest's arrival time (local to destination)
- Scheduled check-in date
- Meeting start time (local to destination)

## Workflow
1. [reuse skill: evaluate-condition-a-check | when: hotel selection | provides: condition a evaluation]
2. If condition a is true (meeting starts before 09:00 on morning after check-in), apply hotel selection logic for condition a
3. Confirm arrival time meets d = true (arrival at or after 22:00 on check-in date)
4. Exclude Qinglan Hotel from selection options
5. Apply remaining hotel selection criteria to determine required hotel

## Verification
- Verify condition a evaluation uses local destination time
- Confirm Qinglan Hotel is explicitly excluded when d = true
- Validate hotel selection against all applicable conditions

## Constraints / Guardrails
- Only applies when d = true (arrival after 22:00)
- Must check condition a first in hotel selection logic
- Qinglan Hotel is explicitly excluded for d = true cases

## Output
Hotel selection result that excludes Qinglan Hotel when d = true
