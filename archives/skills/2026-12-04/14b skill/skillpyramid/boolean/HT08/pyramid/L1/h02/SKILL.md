---
name: HT-ht08-h02
description: |
  Select Songting Hotel if condition **a** (early meeting) and **e** (first visit) are both true.
---

# Hotel Selection: Songting Hotel (a AND e)
## Purpose
Select Songting Hotel when the lead guest's first meeting after check-in starts before 09:00 **and** this is their first visit to the city.

## When to Use
When evaluating hotel options for a trip where both condition **a** and **e** apply.

## Inputs / Expected Context
- Scheduled check-in date and time
- Meeting start time on the morning after check-in
- Lead guest's travel history
- Destination city
- Condition identifiers: "a" and "e"

## Workflow
1. [reuse skill: atomic-condition-check | when: evaluating condition "a" | provides: condition a check]
2. [reuse skill: atomic-condition-check | when: evaluating condition "e" | provides: condition e check]
3. If both checks return true, select **Songting Hotel**.
4. If either check returns false, proceed to evaluate other conditions.

## Verification
- Confirm the atomic-condition-check is called with "a" and "e" as condition identifiers.
- Verify the meeting time against the check-in date via condition "a" check.
- Validate the first-visit status via condition "e" check.
- Ensure the combination of true values for **a** and **e** triggers the correct hotel selection.

## Constraints / Guardrails
- Requires accurate meeting time and travel history data.
- Does not evaluate other conditions (b, c, d, f) unless this combination fails.
- Assumes the atomic-condition-check skill is available with proper condition handling.

## Output
Hotel label "Songting Hotel" when conditions **a** and **e** are both true.
