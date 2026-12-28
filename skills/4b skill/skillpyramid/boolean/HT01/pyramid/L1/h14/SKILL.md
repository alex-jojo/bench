---
name: HT-ht01-h14
description: |
  **Skill:**
---

**Skill:**  
When the lead guest is visiting the destination for the first time (e = true) and arrival is before 22:00 (d = false), the default condition (no other applicable rules) maps to **Qinglan Hotel**.  

**Explanation:**  
- **e = true** (first visit) is the first true condition, overriding others.  
- **d = false** (arrival at 19:30, before cutoff) and **f = false** (single traveler) are irrelevant here.  
- The default (no other conditions apply) selects **Qinglan Hotel** as the correct choice.  

**Unresolved Alternative:**  
If the first visit (e) is true but the stay is for three nights (c = true), the hotel selection would depend on the third condition. However, this case uses the default due to e being the first true condition.  

**Instance-Specific Guidance:**  
- **e = true** and **d = false** trigger the default, leading to **Qinglan Hotel**.  
- Ensure conditions are evaluated in order, with e taking precedence over other factors.

# Hotel Selection for First Visit with Early Arrival

## Purpose
Select Qinglan Hotel when the lead guest's first visit (e = true) and arrival is before 22:00 (d = false), unless condition b (train arrival) applies.

## When to Use
When the lead guest is visiting the destination for the first time (e = true) and arrival is before 22:00 (d = false), **unless** the lead guest's final intercity leg is a train (condition b = true).

## Inputs / Expected Context
- Condition e: true (first visit)
- Condition d: false (arrival before 22:00)
- Condition b: may be true (train arrival)

## Workflow
[reuse skill: select-yunbo-on-train | when: condition b is true | provides: Yunbo Hotel]  
[reuse skill: HT-ht01-h03 | when: condition b is false and e = true and d = false | provides: Qinglan Hotel]

## Verification
Confirm that condition b is false and e = true with d = false, leading to Qinglan Hotel. If condition b is true, verify Yunbo Hotel is selected.

## Constraints / Guardrails
- Only applies when condition b is false and e = true with d = false.
- Overrides other conditions (a, c, d, e, f) if they are false.
- Assumes no conflicting rules from other conditions.

## Output
Qinglan Hotel (unless condition b is true, in which case Yunbo Hotel is selected)
