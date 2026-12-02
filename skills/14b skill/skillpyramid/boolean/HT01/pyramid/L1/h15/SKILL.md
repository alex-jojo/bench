---
name: HT-ht01-h15
description: |
  **Skill for Future Cases:** Delegates condition evaluation to shared logic and applies hotel mapping for specific scenarios.
---

# Skill for Future Cases

## Purpose
Apply hotel selection logic when condition d (arrival ≥22:00) is the first true condition in priority order, using a shared condition evaluation mechanism.

## When to Use
When the lead guest's arrival is at or after 22:00 on the check-in date (d = true) and no higher-priority conditions (a, e) are true.

## Inputs / Expected Context
- Business trip itinerary with explicit a-f facts
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: check condition priority order | provides: first true condition]
2. Confirm the first true condition is d (arrival ≥22:00)
3. Map to Songting Hotel per predefined rule
4. Verify no higher-priority conditions (a, e) are true

## Verification
- Confirm shared skill returns d as first true condition
- Validate hotel mapping to Songting Hotel
- Ensure conditions a and e are false (no overlapping triggers)

## Constraints / Guardrails
- Requires explicit confirmation of d as first true condition
- Assumes higher-priority conditions (a, e) are false
- Does not handle hotel selection if shared skill returns different condition

## Output
Songting Hotel selection confirmed for arrivals ≥22:00 with no conflicting higher-priority conditions
