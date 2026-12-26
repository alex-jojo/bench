---
name: HT-ht05-h03
description: |
  Selects the contract hotel based on priority conditions: train arrival (b) takes precedence over meeting time (a).
---

## Purpose
Selects the contract hotel based on priority conditions: train arrival (b) takes precedence over meeting time (a).

## When to Use
When the lead guest's final intercity leg is a train (condition b is true) or the meeting starts at 08:59 (condition a is true), prioritizing train arrivals.

## Inputs / Expected Context
- Condition b: True (train arrival) or False (not a train)
- Condition a: True (meeting at 08:59) or False
- Other conditions (c, d, e, f) may be true or false

## Workflow
1. Evaluate if **condition b** (train arrival) is true.  
   - If **true**, [reuse skill: train-arrival-hechuan | when: train arrival | provides: Hechuan Hotel].  
2. If **b is false**, evaluate if **condition a** (meeting at 08:59) is true.  
   - If **true**, select **Songting Hotel**.  
3. If **both b and a are false**, delegate to other conditions (c, d, e, f) or use the default (Qinglan Hotel).

## Verification
- Confirm the lead guest's final intercity leg type (train, high-speed train, or conventional passenger train).  
- Verify the selected hotel matches the logic (Hechuan Hotel for train arrivals, Songting Hotel for 08:59 meetings).  

## Constraints / Guardrails
- **Condition b** takes precedence over **condition a**.  
- Only applies when **b is true** or **a is true**.  
- Does not conflict with other conditions (c, d, e, f) when applicable.  

## Output
- **Hechuan Hotel** if **b is true** (train arrival).  
- **Songting Hotel** if **a is true** and **b is false**.  
- Default (Qinglan Hotel) if all conditions are false.
