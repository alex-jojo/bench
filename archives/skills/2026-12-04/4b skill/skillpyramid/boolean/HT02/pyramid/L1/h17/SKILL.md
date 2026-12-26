---
name: HT-ht02-h17
description: |
  **Skill:**
---

**Skill:**  
When the lead guest travels by train (condition b is true), the hotel is determined by the **train arrival timing** and **first visit status** (e). If the arrival is after 22:00 (d true) and the lead guest has not visited before (e false), the hotel is **Yunbo Hotel**.  

**Observations:**  
- **Condition b** is true (train).  
- **Condition d** is true (arrival at 22:30 ≥ 22:00).  
- **Condition e** is false (lead guest has visited before).  

**Resolution:**  
Since condition b is true, the hotel is determined by train-related rules. The arrival after 22:00 (d true) and the lead guest's prior visit (e false) align with **Yunbo Hotel**.  

**Unresolved Alternative:**  
If the train arrival timing or visit status differed, **Hechuan Hotel** might apply.  

**Label:** Yunbo Hotel

# Select Songting Hotel for Meeting Before 09:00

## Purpose  
Determine the contract hotel as Songting Hotel when condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## When to Use  
- When condition a (meeting before 09:00) is true and is the first valid condition in the evaluation sequence.

## Inputs / Expected Context  
- Condition a: Meeting starts strictly before 09:00 on the day after check-in.  
- Other conditions (b, c, d, e, f) are either false or not evaluated first.

## Workflow  
1. Check if condition a is true (meeting starts before 09:00).  
   - [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection]  
2. If a is false, check condition b (train arrival).  
   - If b is true, proceed with train-related rules.  
   - If b is false, check condition c (at least three nights), etc.

## Verification  
- Confirm the meeting time is strictly before 09:00 on the day after check-in.  
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.

## Constraints / Guardrails  
- Only applies when condition a is the first true condition in the evaluation sequence.  
- Does not override other conditions if they are true and evaluated first.  
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).

## Output  
Songting Hotel
