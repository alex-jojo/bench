---
name: HT-ht12-h08
description: |
  **Skill for Instance H08 with Shared Evaluation Override**
---

# Evaluate Conditions in Strict Order with Hechuan Hotel Restriction

## Purpose
Delegate hotel selection to the shared evaluation logic while enforcing a rule to avoid *Hechuan Hotel* when both **e** (first visit) and **d** (arrival after 22:00) are true.

## When to Use
When determining which hotel to book for a trip where the lead guest is visiting the destination for the first time and arriving after 22:00 on the check-in date, while still following the shared evaluation order for conditions.

## Inputs / Expected Context
- A business trip itinerary with observations about:
  - Meeting times after check-in (condition a)
  - Lead guest's final intercity transportation (condition b)
  - Booking duration (condition c)
  - Hotel arrival time (condition d)
  - First visit status (condition e)
  - Number of travelers (condition f)

## Workflow
1. [reuse skill: ht-evaluate-conditions-in-order | when: evaluating hotel selection | provides: condition-based hotel mapping]
2. If the shared evaluation returns *Hechuan Hotel* and both **e** (first visit) and **d** (arrival after 22:00) are true, override the result to *Qinglan Hotel*.
3. Otherwise, use the hotel selected by the shared evaluation.

## Verification
- Confirm that the shared evaluation is used first.
- Validate that *Hechuan Hotel* is excluded when both **e** and **d** are true.
- Ensure the default hotel (*Qinglan Hotel*) is used only when all conditions are false or when the override applies.

## Constraints / Guardrails
- The shared evaluation order (a → b → c → d → e → f) must be strictly followed.
- The override rule (exclude *Hechuan Hotel* when e and d are true) applies only after the shared evaluation.
- Do not modify the shared evaluation logic directly; only apply the override when necessary.

## Output
The selected hotel name (Songting, Yunbo, Hechuan, or Qinglan) based on the shared evaluation, with *Hechuan Hotel* excluded when both **e** and **d** are true.
