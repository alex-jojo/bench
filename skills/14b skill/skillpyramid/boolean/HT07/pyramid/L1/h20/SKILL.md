---
name: HT-ht07-h20
description: |
  **Skill Induction with Default Reuse**
---

**Skill Induction**  
For trips with a 3-night stay (c = true), the correct hotel is **Hechuan Hotel**, not Qinglan Hotel. The lead guest’s first visit (e = true) and late arrival (d = false) do not override this. When conditions a, b, and c are all false, the default Qinglan Hotel is selected via reuse delegation to the shared fallback rule.  

**Unresolved Alternatives**  
- The mapping between conditions and hotels for e (first visit) or other conditions remains unspecified.  
- No evidence rules out that a different condition (e.g., e) might apply in future cases with conflicting facts.  

**Instance-Specific Guidance**  
Prioritize the 3-night stay (c) condition when selecting Hechuan Hotel. When conditions a, b, and c are all false, delegate to the shared default-hotel-selection rule.

## Purpose
Select Hechuan Hotel for 3-night stays (c = true) and delegate to the shared default-hotel-selection rule when conditions a, b, and c are all false.

## When to Use
Triggered when:
- Condition c (three-night stay) is true, or
- Conditions a, b, and c are all false.

## Inputs / Expected Context
- Evaluation status of conditions a, b, and c
- Hotel selection process has reached the fallback stage if c is false

## Workflow
1. Confirm that condition c (three-night stay) is true.
2. If condition c is true, select Hechuan Hotel.
3. If condition c is false, check if conditions a, b, and c are all false.
4. If conditions a, b, and c are all false, [reuse skill: default-hotel-selection | when: a, b, c are all false | provides: select Qinglan Hotel].

## Verification
- When condition c is true, confirm that Hechuan Hotel is selected.
- When conditions a, b, and c are all false, confirm that the default-hotel-selection rule is triggered and Qinglan Hotel is selected.

## Constraints / Guardrails
- Only applies when condition c is true or conditions a, b, and c are all false.
- Does not override conditions d, e, or f if they are true.
- Requires explicit confirmation of condition c or the fallback state.

## Output
Hechuan Hotel for 3-night stays or Qinglan Hotel via default selection when conditions a, b, and c are all false.
