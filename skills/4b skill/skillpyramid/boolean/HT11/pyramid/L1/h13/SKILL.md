---
name: HT-ht11-h13
description: |
  **Skill:**
---

**Skill:**  
Determine the contract hotel based on specific conditions, with a reuse reference to the hotel-selection-based-on-condition-priority skill for priority evaluation.

## Purpose  
Delegate hotel selection to a shared condition-priority skill, leveraging its logic for condition evaluation and train-arrival-late-check-in delegation.

## When to Use  
- Condition **a** (meeting before 09:00) is true  
- Conditions **b** (train arrival) and **d** (arrival after 22:00) are both true  
- Condition **c** (3+ night booking) is true  
- Default: **Qinglan Hotel**  

## Inputs / Expected Context  
- Condition **a**: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition **b**: Lead guest arrives by train (high-speed or conventional).  
- Condition **c**: Booking covers at least three consecutive nights.  
- Condition **d**: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: a, b, c, d | provides: Hotel selection based on condition priority]  
2. The shared skill evaluates conditions in order (a → b → c → d) and delegates to train-arrival-late-check-in when **b** and **d** are both true.  
3. The output hotel is determined by the first true condition or default logic.  

## Verification  
- Confirm the shared skill correctly evaluates conditions in priority order.  
- Ensure the train-arrival-late-check-in skill is used only when **b** and **d** are both true.  
- Validate that the first true condition dictates the hotel selection.  

## Constraints / Guardrails  
- The shared skill handles all condition prioritization and delegation.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  
- train-arrival-late-check-in is only used when conditions **b** and **d** are both true.  

## Output  
**Songting Hotel** (if **a** is true), **Yunbo Hotel** (if **b** and **d** are true), **Hechuan Hotel** (if **c** is true), or **Qinglan Hotel** (default).
