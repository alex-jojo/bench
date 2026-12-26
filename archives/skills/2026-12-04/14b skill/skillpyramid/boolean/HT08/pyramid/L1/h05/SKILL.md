---
name: HT-ht08-h05
description: |
  **Skill Induction with Reused Condition Check for Early Meeting:**
---

# Early Meeting First-Visit Hotel Induction
## Purpose
Determine hotel selection when condition a (early meeting) and e (first visit) are true, using atomic condition checks to avoid incorrect mappings.

## When to Use
When evaluating hotel selection for trips where [reuse skill: atomic-condition-check | when: condition a | provides: condition a check] is true and [reuse skill: atomic-condition-check | when: condition e | provides: condition e check] is true.

## Inputs / Expected Context
- Trip itinerary with meeting time, arrival details, and visit status
- Group size information
- Stay duration

## Workflow
1. Use [reuse skill: atomic-condition-check | when: condition a | provides: condition a check] to verify if the meeting starts before 09:00.
2. Use [reuse skill: atomic-condition-check | when: condition e | provides: condition e check] to confirm if this is the lead guest's first visit.
3. If both checks return true:
   - Exclude "Songting Hotel" from selection
   - Prioritize conditions involving [reuse skill: atomic-condition-check | when: condition d | provides: condition d check] (late arrival) or [reuse skill: atomic-condition-check | when: condition f | provides: condition f check] (group size ≥2) if applicable
4. Evaluate remaining conditions using atomic checks to determine final hotel mapping.

## Verification
- Confirm atomic checks for conditions a, e, d, and f are called with correct parameters
- Validate exclusion of "Songting Hotel" when a and e are true
- Ensure fallback logic considers d and f conditions

## Constraints / Guardrails
- Only applies when a and e are both true
- Requires explicit atomic check results for condition mapping
- Does not assume hotel mappings beyond exclusion rules

## Output
Hotel selection recommendation based on condition checks, excluding "Songting Hotel" when a and e are true
