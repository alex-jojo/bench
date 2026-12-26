---
name: HT-ht01-h03
description: |
  **Skill for Future Cases (Instance H03):**
---

# Skill for Future Cases (Instance H03)

## Purpose
Determine the correct hotel selection for business trips by reusing condition evaluation and applying instance-specific logic for condition c.

## When to Use
When processing business trip itineraries where the lead guest arrives before 22:00 on the check-in date (d = false) and the stay includes three consecutive nights (c = true).

## Inputs / Expected Context
- A business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- The condition priority order (a > d > e > c > b > f)
- [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. If the first true condition is **c** (three consecutive nights), apply instance-specific logic to exclude Hechuan Hotel and select the appropriate hotel (confirmed via feedback).
3. If all conditions are false, apply the default hotel selection (e.g., Qinglan Hotel).

## Verification
- Confirm the shared skill correctly identifies the first true condition in priority order
- Validate that condition c explicitly excludes Hechuan Hotel when true
- Ensure the default option is applied only when no conditions are met

## Constraints / Guardrails
- Requires all six facts (a-f) to be explicitly defined
- Instance-specific logic for condition c must be explicitly maintained
- Cannot resolve hotel mappings without condition-specific rules

## Output
The correct hotel label (Songting, Yunbo, Hechuan, or Qinglan) based on condition evaluation and instance-specific rules
