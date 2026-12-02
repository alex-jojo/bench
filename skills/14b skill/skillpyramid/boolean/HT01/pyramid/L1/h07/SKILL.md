---
name: ht-ht01-h07
description: |
  **Skill:**
---

Applies hotel selection rule when conditions a (early meeting) and e (first visit) are true, using a shared condition evaluation mechanism.

# Hotel Selection Rule for HT-ht01-h07

## Purpose
Determine that Hechuan Hotel should not be selected when conditions a (meeting before 09:00) and e (first visit) are both true, using a shared condition evaluation mechanism.

## When to Use
When the lead guest's first visit (e) and an early meeting (a) are both true, and the initial hotel selection incorrectly chose Hechuan Hotel.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. If the first true condition is **a (meeting before 09:00)** and **e (first visit)** are both true (note: a takes precedence in evaluation), apply the rule: **do not select Hechuan Hotel**.
3. The correct hotel is determined by the first true condition, though exact hotel mapping remains unresolved in this case.

## Verification
- Confirm the shared condition evaluation returns the correct first true condition.
- Validate that Hechuan Hotel is excluded when both a and e are true.
- Ensure the unresolved hotel mapping is acknowledged as a separate issue.

## Constraints / Guardrails
- Does not resolve hotel mappings, only applies exclusion rule based on condition evaluation.
- Requires all six facts (a-f) to be explicitly defined.
- Cannot confirm hotel selection without resolving the unresolved mapping.

## Output
A determination that Hechuan Hotel is excluded under conditions a and e, with the first true condition identified via the shared evaluation.
