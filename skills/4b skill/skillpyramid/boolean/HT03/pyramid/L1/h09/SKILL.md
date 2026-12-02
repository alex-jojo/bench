---
name: HT-ht03-h09
description: |
  **Skill:**
---

**Skill:**  
If condition **a** (meeting starts strictly before 09:00 on the morning after check-in) is true, the hotel is **Songting Hotel**. When condition **b** (train arrival) is true, delegate to the train-arrival-hotel-selection skill.

**Evidence:**  
- The example input satisfies **a** (meeting at 08:30 on the day after check-in), and the correct label was **Songting Hotel**.  
- **b** (train arrival) and **d** (arrival at 22:30) are also true, but **a** was evaluated first and triggered the correct label.  

**Unresolved Alternatives:**  
- If **a** is false, the decision may depend on **b** (train arrival) or **d** (arrival time), but the example does not clarify this.  
- The mapping of other conditions (e.g., **b**, **d**, or the default) to hotels remains untested in this case.  

**Instance-Specific Guidance:**  
Prioritize **a** first. If true, select **Songting Hotel**. If **a** is false, evaluate **b** (train arrival). If **b** is true, [reuse skill: train-arrival-hotel-selection | when: train arrival | provides: Hechuan Hotel]. Otherwise, evaluate **d**, **e**, or the default based on remaining facts.

# HT-ht03-h09

## Purpose  
Selects Songting Hotel if condition a is true. If condition b (train arrival) is true, delegates to the train-arrival-hotel-selection skill.

## When to Use  
- Condition **a** is true.  
- Condition **b** is true (train arrival).  

## Inputs / Expected Context  
- Lead guest's final intercity leg is a train (high-speed or conventional passenger train).  
- Meeting starts strictly before 09:00 on the morning after check-in.  

## Workflow  
1. Evaluate condition **a** (meeting starts before 09:00 on the morning after check-in).  
2. If **a** is true, select **Songting Hotel**.  
3. If **a** is false, evaluate condition **b** (train arrival).  
4. If **b** is true, [reuse skill: train-arrival-hotel-selection | when: train arrival | provides: Hechuan Hotel].  
5. If **b** is false, evaluate condition **d** (arrival at or after 22:00 on check-in date), **e** (first visit), or the default.  

## Verification  
- Confirm the lead guest's final intercity leg is a train or the meeting starts before 09:00.  
- Validate the selected hotel matches the feedback for the applicable condition.  

## Constraints / Guardrails  
- Only applies when **a** is true or **b** is true (train arrival).  
- Overrides other conditions (c, d, e, f) if **a** or **b** is true.  

## Output  
**Songting Hotel** (if condition a is true) or **Hechuan Hotel** (if condition b is true and train arrival is confirmed).
