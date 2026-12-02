---
name: HT-ht03-h05
description: |
  Selects the contract hotel based on the first true condition (a, c, d, e, f) or delegates to train-arrival-hotel-selection when condition b is true.
---

# HT-ht03-h05 Hotel Selection

## Purpose
Selects the contract hotel based on the first true condition (a, c, d, e, f) or delegates to train-arrival-hotel-selection when condition b is true.

## When to Use
- Condition **b** (train route) is true.
- Conditions **a**, **c**, **d**, **e**, or **f** are true in order of priority.

## Inputs / Expected Context
- Lead guest's final intercity leg (condition b).
- Meeting start time (condition a).
- Check-in date and arrival time (condition d).
- First visit status (condition e).
- Trip size (condition f).

## Workflow
1. Evaluate condition **b** (train route).  
   [reuse skill: train-arrival-hotel-selection | when: b is true | provides: Hechuan Hotel]  
2. If **b** is false, evaluate conditions **a**, **c**, **d**, **e**, and **f** in order.  
   - If **a** is true (meeting starts before 09:00), select **Songting Hotel**.  
   - If **a** is false, evaluate **c** (three consecutive nights). If true, select based on **c**.  
   - If **c** is false, evaluate **d** (arrival at ≥22:00). If true, select based on **d**.  
   - If **d** is false, evaluate **e** (first visit). If true, select based on **e**.  
   - If **e** is false, evaluate **f** (at least two people). If true, select based on **f**.  
   - If all are false, use the default (**Qinglan Hotel**).

## Verification
- Confirm condition **b** is true to delegate to train-arrival-hotel-selection.  
- Validate hotel selection aligns with the first true condition (a, c, d, e, f) when **b** is false.  
- Ensure the default (**Qinglan Hotel**) is used when all conditions are false.

## Constraints / Guardrails
- Only delegates to train-arrival-hotel-selection when **b** is true.  
- Overrides other conditions (a, c, d, e, f) if **b** is true.  
- Preserves original logic for conditions **a**, **c**, **d**, **e**, and **f** when **b** is false.

## Output
- **Hechuan Hotel** (when **b** is true).  
- **Songting Hotel** (when **a** is true).  
- **Qinglan Hotel** (default when all conditions are false).  
- Hotel based on **c**, **d**, **e**, or **f** as applicable.
