---
name: HT-ht01-h09
description: |
  **Skill:**
---

**Skill:**  
When the lead guest arrives by train (condition b is true), the hotel is selected based on the arrival time (d is true) and the three-night stay (c is true). The first true condition (b) overrides others, but the final decision aligns with the arrival timing and stay duration.  

**Workflow**
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: (condition d is true AND condition c is true) AND (condition b is false) | provides: Qinglan Hotel]

## Purpose
Select hotel based on train arrival and other conditions when applicable.

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) and other conditions (d, c) are also met.

## Inputs / Expected Context
- Condition b: true (train arrival)
- Condition d: true (arrival at or after 22:00)
- Condition c: true (three-night stay)
- Other conditions (a, e, f): irrelevant or false

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]
[reuse skill: HT-ht01-h03 | when: (condition d is true AND condition c is true) AND (condition b is false) | provides: Qinglan Hotel]

## Verification
Confirm that condition b is true and the hotel is Yunbo Hotel when applicable. Verify that Qinglan Hotel is selected when conditions d and c are true but b is false.

## Constraints / Guardrails
- Only applies when condition b is true for Yunbo Hotel selection.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Yunbo Hotel when condition b is true; Qinglan Hotel when conditions d and c are true but b is false.
