---
name: ht-ht08-h16
description: |
  Hotel selector for scenario where condition a (meeting before 09:00) is the first true condition
---

## Skill Induction for H16

**Observations Established:**
- **Condition a (meeting before 09:00)**: True (08:20 meeting).  
- **Condition b (intercity train arrival)**: True (train from neighboring city).  
- **Condition d (arrival after 22:00)**: True (23:10 check-in).  
- **Condition f (multiple travelers)**: True (lead guest + colleague).  

**Key Deductions:**
- The first true condition is **a**, which prioritizes hotels aligned with early morning meetings.  
- **Hechuan Hotel** was submitted but marked incorrect, ruling it out for this scenario.  
- **Default** (if all conditions false) is irrelevant here, as **a** is true.  

## Purpose
Determines hotel selection when condition `a` (meeting before 09:00) is the first true condition in the evaluation sequence.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. [reuse skill: condition-a-hotel-selector | when: a is true | provides: hotel selection for condition a]
3. If `a` is overridden by a later condition (e.g., `b` or `c`), defer to those conditions
4. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm hotel selection aligns with condition `a` prioritization
- Validate evaluation order (`a → b → c`) is respected
- Ensure default hotel (Hechuan) is used when all conditions are false

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence
