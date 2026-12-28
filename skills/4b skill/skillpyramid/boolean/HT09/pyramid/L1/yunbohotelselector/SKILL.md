---
name: YunboHotelSelector
description: |
  Selects Yunbo Hotel when condition a (meeting before 09:00) is true, Hechuan Hotel when condition b (train arrival) is true, and follows the first true condition rule with train arrival override.
---

# YunboHotelSelector

## Purpose  
Select the appropriate hotel based on the first true condition (a, b, c, d, e, f) with train arrival (b) overriding other conditions.

## When to Use  
- When condition **a** (meeting before 09:00) is true.  
- When condition **b** (train arrival) is true.  
- When other conditions (c, d, e, f) are true and not overridden by a or b.  

## Inputs / Expected Context  
- Conditions **a**, **b**, **c**, **d**, **e**, **f** are evaluated in order.  
- The lead guest's arrival method, meeting time, and trip details are critical for condition checks.  

## Workflow  
1. Check if condition **a** is true (meeting before 09:00 on the day after check-in).  
   - If true, select **Yunbo Hotel**.  
   - Exclude **Songting Hotel** when **a** is true.  
2. If **a** is false, check if condition **b** (train arrival) is true.  
   - If true, reuse the `select-hechuan-on-train-arrival` skill to select **Hechuan Hotel**.  
3. If **b** is false, evaluate remaining conditions (c, d, e, f) in order.  
   - Use the first true condition to select the hotel.  
   - If all conditions are false, default to **Qinglan Hotel**.  

## Verification  
- Confirm the lead guest's meeting time matches condition **a**.  
- Validate that condition **b** (train arrival) is correctly evaluated and delegated.  
- Ensure no conflicts between conditions (e.g., **a** and **b** both true).  

## Constraints / Guardrails  
- Only applies when condition **a** is true or **b** is true.  
- Delegates to `select-hechuan-on-train-arrival` when **b** is true.  
- Overrides other rules if **a** or **b** are evaluated first.  
- Resolves conflicts by prioritizing **Yunbo Hotel** for **a** and **Hechuan Hotel** for **b**.  

## Output  
**Yunbo Hotel** if condition **a** is true. **Hechuan Hotel** if condition **b** is true. **Qinglan Hotel** if all conditions are false.  
[reuse skill: select-hechuan-on-train-arrival | when: condition b is true | provides: Hechuan Hotel selection]
