---
name: HT-ht08-h03
description: |
  Determine hotel selection based on late arrival and train travel using shared atomic condition checks.
---

# Hotel Selection Based on Late Arrival and Train Travel
## Purpose
Select the appropriate hotel when the lead guest arrives at or after 22:00 on the check-in date (d = true) and takes a train (b = true), using shared atomic condition checks for evaluation.

## When to Use
When evaluating hotel selection conditions that involve late arrival (d) and train travel (b), and needing to verify condition a (early meeting) as a fallback.

## Inputs / Expected Context
- Hotel arrival date/time
- Lead guest's final intercity travel mode
- Meeting start time on the morning after check-in
- Scheduled check-in date

## Workflow
1. [reuse skill: atomic-condition-check | when: check condition d | provides: condition d status]
   - Input: condition identifier = "d", arrival date/time
2. [reuse skill: atomic-condition-check | when: check condition b | provides: condition b status]
   - Input: condition identifier = "b", travel mode
3. [reuse skill: atomic-condition-check | when: check condition a | provides: condition a status]
   - Input: condition identifier = "a", meeting time, check-in date
4. If d = true AND b = true, prioritize the hotel associated with this condition (e.g., Songting Hotel).
5. If a = true (early meeting) takes precedence over other conditions, use the corresponding hotel.
6. If none of the conditions apply, use the default hotel (Qinglan Hotel).

## Verification
- Confirm arrival time matches d = true via atomic-condition-check.
- Validate travel mode matches b = true via atomic-condition-check.
- Verify meeting time matches a = true via atomic-condition-check.
- Ensure fallback to default hotel when all conditions are false.

## Constraints / Guardrails
- Only applies to conditions involving d, b, and a.
- Does not evaluate other conditions (c, e, f).
- Assumes hotel mappings are predefined and consistent.

## Output
Selected hotel based on conditions d, b, and a, or the default hotel.
