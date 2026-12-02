---
name: HT-ht01-h12
description: |
  Selects Qinglan Hotel when all priority conditions fail and group size ≥2
---

# Hotel Selection for Group Size

## Purpose
Selects Qinglan Hotel when all priority conditions (a-d) are false and the trip includes at least two people.

## When to Use
- When evaluating hotel options after condition-evaluation-priority framework
- When group size (f) is ≥2 and all priority conditions fail
- As a fallback when other condition-specific rules don't apply

## Inputs / Expected Context
- Trip itinerary with check-in date/time
- Meeting schedule (a)
- Intercity transportation type (b)
- Stay duration (c)
- Arrival time (d)
- Lead guest's visit status (e)
- Group size (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: conditions a-d evaluated | provides: priority-based hotel selection]
2. If the result is the default (all a-d false):
   a. Check if group size (f) ≥2
   b. If true, select Qinglan Hotel
   c. If false, use default from condition-evaluation-priority

## Verification
- Confirm Qinglan Hotel selection when all a-d are false and f ≥2
- Validate default fallback when f <2
- Ensure proper delegation to condition-evaluation-priority

## Constraints / Guardrails
- Must use condition-evaluation-priority as the primary evaluation
- Cannot override condition-specific mappings in parent skills
- Requires complete condition evaluation before default fallback
- Only applies when group size ≥2

## Output
- Qinglan Hotel when a, b, c are false and f ≥2
- Default hotel from condition-evaluation-priority otherwise
