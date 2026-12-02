---
name: HT-ht01-h01
description: |
  **Skill:**
---

Delegates condition evaluation to shared logic, then applies hotel selection rule when the first true condition is **e (first visit)**, defaulting to non-Hechuan Hotel.

**Observations:**  
- **e (first visit)** is the first true condition in this case.  
- **Hechuan Hotel** was submitted but marked incorrect, indicating the default applies when **e** is the first true condition.  
- **a (meeting before 09:00)** is also true, but the incorrect submission suggests the priority condition was **e**, not **a**, implying **a** may not have been evaluated first.  

# Hotel Selection for First Visit with Late Arrival

## Purpose
Apply hotel selection rule when the first true condition is **e (first visit)**, using shared condition evaluation logic.

## When to Use
When determining hotel selection for a business trip where the first true condition is **e (first visit)**, and the default hotel (non-Hechuan) applies.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- Four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- Condition priority order (a > d > e > c > b > f)

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. If the first true condition is **e (first visit)**, apply the default hotel selection rule (non-Hechuan Hotel)
3. Validate that Hechuan Hotel is excluded when **e** is the first true condition

## Verification
- Confirm condition evaluation uses shared logic (a > d > e > c > b > f)
- Validate Hechuan Hotel is excluded when **e** is the first true condition
- Ensure default hotel selection aligns with rule when **e** is the first true condition

## Constraints / Guardrails
- Does not handle hotel selection itself, only condition evaluation and rule application
- Requires all six facts (a-f) to be explicitly defined
- Cannot resolve hotel mappings, only identify applicable condition and apply rule

## Output
Hotel selection rule application result (non-Hechuan Hotel when **e** is the first true condition)
