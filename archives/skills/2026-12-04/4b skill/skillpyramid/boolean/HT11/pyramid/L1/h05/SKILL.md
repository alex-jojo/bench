---
name: HT-ht11-h05
description: |
  **Skill:**
---

**Skill:**  
Determine the contract hotel based on the first true condition among a, b, c, or default d. When applicable, delegate to specialized rules for train-arrival-late-check-in scenarios.

**Instance-Specific Guidance:**  
- **a** (meeting before 09:00) is true in this case, but the correct hotel is not Hechuan.  
- **b** (train arrival) is false (flight), **c** (three+ nights) is false (two nights), and **d** (arrival at 22:00+) is false (20:30).  
- The default **d** is not triggered, so the hotel must be determined by **a**. However, the example’s feedback indicates **a** does not map to Hechuan.  

**Unresolved Alternative:**  
The mapping of **a** to hotels is unclear, but the correct hotel must satisfy **a**'s criteria. Since **a** is true, the correct hotel is likely **Yunbo Hotel** or **Qinglan Hotel** (other than Hechuan). Further data is needed to confirm.

# HT-ht11-h05: Hotel Selection Based on First True Condition

## Purpose  
Determine the contract hotel based on the first true condition among a, b, c, or default d. When applicable, delegate to specialized rules for train-arrival-late-check-in scenarios.

## When to Use  
- Condition a (meeting before 09:00) is true  
- Conditions b (train arrival) and d (arrival after 22:00) are both true  
- Condition c (three+ nights) is true  
- Default condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.  
- Condition b: Lead guest arrives by train (high-speed or conventional).  
- Condition c: Booking covers at least three consecutive nights.  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: conditions a, b, c, d | provides: first true condition]  
2. Based on the result of the shared skill, select the hotel accordingly.  

## Verification  
- Confirm the first true condition and its associated hotel criteria.  
- Validate that the train-arrival-late-check-in skill is only used when conditions b and d are both true.  

## Constraints / Guardrails  
- Only applies when the first true condition is a, b, c, or d.  
- Overrides other conditions if they are false but not the first true condition.  
- train-arrival-late-check-in is only used when conditions b and d are both true.  

## Output  
Hotel selected based on the first true condition or default logic. Specialized rules (train-arrival-late-check-in) override when applicable.
