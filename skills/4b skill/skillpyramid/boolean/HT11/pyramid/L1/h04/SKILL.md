---
name: HT-ht11-h04
description: |
  **Skill Extracted:**
---

**Skill Extracted:**  
If the lead guest's first meeting starts strictly before 09:00 on the day after check-in (condition **a** is true), the required hotel is **Hechuan Hotel**. If conditions **b** (train arrival) and **d** (arrival after 22:00) are both true, reuse the train-arrival-late-check-in skill to select **Yunbo Hotel**.

# Train Arrival and Late Check-In Hotel Selection  

## Purpose  
Determine the contract hotel when the lead guest's first meeting starts before 09:00 on the day after check-in (condition a) or when the lead guest arrives by train and the arrival time is after 22:00 (conditions b and d).

## When to Use  
- Condition a (meeting before 09:00) is true  
- Or, conditions b (train arrival) and d (arrival after 22:00) are both true  

## Inputs / Expected Context  
- Condition a: Lead guest’s first meeting starts before 09:00 on the day after check-in.  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. [reuse skill: hotel-selection-based-on-condition-priority | when: conditions a, b, c, d | provides: hotel selection based on first true condition]  
   - The shared priority evaluation skill handles condition a (Hechuan Hotel) and b/d (Yunbo Hotel) as part of its logic.  
2. If the shared skill returns **Hechuan Hotel** (for condition a) or **Yunbo Hotel** (for b/d), apply the result directly.  
3. If the shared skill returns other hotels (e.g., based on conditions c or d), follow its output.  

## Verification  
- Confirm condition a is true → **Hechuan Hotel** via shared skill.  
- Confirm conditions b and d are true → **Yunbo Hotel** via shared skill.  
- Ensure the shared skill evaluates conditions in priority order (a → b → c → d).  

## Constraints / Guardrails  
- Prioritize condition a over other conditions.  
- Only apply train-arrival-late-check-in when conditions b and d are both true (handled by shared skill).  
- Overrides other conditions (c, e, f) if they are false but not the first true condition.  

## Output  
**Hechuan Hotel** (when condition a is true) or **Yunbo Hotel** (when conditions b and d are true) via shared skill logic.
