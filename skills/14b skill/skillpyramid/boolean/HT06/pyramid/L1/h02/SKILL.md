---
name: HT-ht06-h02
description: |
  **Skill Induction with Default Fallback**
---

**Skill Induction**  
When the lead guest travels alone (f is false), has a pre-09:00 meeting (a is true), arrives by train (b is true) but not after 22:00 (d is false), and has 3 consecutive nights (c is true) but it's not their first visit (e is false), the **default** hotel selection mechanism is triggered.  

- **Ruled out**: The three conditions (e.g., `(a AND f)`, `(b AND d)`, `(c AND e)`) all fail because individual facts like `f` (traveling alone), `d` (arrival after 22:00), and `e` (first visit) are false.  
- **Unresolved alternatives**: No evidence confirms or denies whether other conditions (e.g., `d` being true or `e` being true) would override the default in similar cases.  

**Instance-specific guidance**: If any of the three conditions (e.g., `a AND f`, `b AND d`, `c AND e`) are true in future cases, their corresponding hotel (non-default) should be prioritized. Otherwise, delegate to the default hotel selection fallback.

## Workflow
1. Confirm that conditions `(a AND f)`, `(b AND d)`, and `(c AND e)` are all false
2. [reuse skill: default-hotel-selection-when-all-conditions-false | when: all six conditions (a, c, d, b, e, f) are false | provides: fallback to Qinglan Hotel]
3. Return the hotel selected by the fallback mechanism

## Verification
- Confirm that conditions `(a AND f)`, `(b AND d)`, and `(c AND e)` are explicitly evaluated as false
- Validate that the fallback skill was triggered and returned Qinglan Hotel as the default selection

## Constraints / Guardrails
- Only applicable when the three composite conditions `(a AND f)`, `(b AND d)`, and `(c AND e)` are all false
- Cannot override any condition that would have been triggered earlier in the evaluation sequence
- Fallback mechanism must be explicitly invoked through the shared skill reference
