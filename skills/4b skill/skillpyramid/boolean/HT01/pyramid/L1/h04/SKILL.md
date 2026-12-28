---
name: HT-ht01-h04
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's first meeting after check-in starts strictly before 09:00 (condition **a** is true), select **Hechuan Hotel**. If **a** is false, and the lead guest's final intercity leg is a train (condition **b** is true), reuse the select-yunbo-on-train skill. Otherwise, follow unresolved alternatives based on other conditions.

**Unresolved Alternatives:**  
- If **a** is false, but **d** (arrival after 22:00) or **e** (first visit) is true, the hotel selection depends on untested combinations of these facts.  
- The mapping of **b** (train arrival) or **c** (3 nights) to hotels is not confirmed in this case.  

**Instance-Specific Guidance:**  
In this scenario, **a** is true (meeting at 08:59), so **Hechuan Hotel** is correct. If the meeting were at 09:00 or later, **d** or **e** would need to be evaluated next.

# Hotel Selection Based on Check-In Time

## Purpose
Select Hechuan Hotel if the lead guest's first meeting after check-in starts before 09:00. If not, reuse the select-yunbo-on-train skill when the final intercity leg is a train.

## When to Use
- When condition **a** (meeting before 09:00) is true.
- When condition **b** (train arrival) is true and **a** is false.

## Inputs / Expected Context
- Condition **a**: true (meeting before 09:00)
- Condition **b**: true (train arrival) if **a** is false
- Other conditions (c, d, e, f): relevant if **a** is false

## Workflow
[reuse skill: HT-ht01-h03 | when: condition **a** is true | provides: Hechuan Hotel]  
[reuse skill: select-yunbo-on-train | when: condition **b** is true and **a** is false | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h16 | when: condition **a** is false and **b** is false | provides: unresolved alternatives]

## Verification
Confirm that:
- **Hechuan Hotel** is selected if **a** is true.
- **Yunbo Hotel** is selected if **a** is false but **b** is true.
- Unresolved alternatives are applied if neither **a** nor **b** is true.

## Constraints / Guardrails
- Only applies when **a** is true or **b** is true (with **a** false).
- Overrides other conditions (c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions when **a** or **b** is true.

## Output
Hechuan Hotel (if **a** is true) or Yunbo Hotel (if **b** is true and **a** is false)
