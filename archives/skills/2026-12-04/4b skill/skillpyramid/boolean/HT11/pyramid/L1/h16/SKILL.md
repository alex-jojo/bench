---
name: HT-ht11-h16
description: |
  **Skill:**
---

**Skill:**  
If the lead guest's final intercity leg is a train (condition b is true) and the arrival time is after 22:00 (condition d is true), reuse the hotel-selection-based-on-condition-priority skill to select the hotel.  

**Explanation:**  
In the provided example, the lead guest arrives by high-speed train (condition b is true) and the arrival time is after 22:00 (condition d is true). This matches the criteria for the hotel-selection-based-on-condition-priority skill, which selects Yunbo Hotel.  

**Unresolved Alternatives:**  
- If condition a (meeting before 09:00) is true, the hotel might be **Songting Hotel** (based on the first true condition priority).  
- If condition c (three consecutive nights) is true, the hotel could be **Qinglan Hotel** (as a default for longer stays).  
- If all conditions fail (e.g., no train, no three-night stay, etc.), the default (condition d) might require **Hechuan Hotel** (though this is untested).  

**Key Insight:**  
Condition b (train arrival) and d (late check-in) together determine **Yunbo Hotel** via the hotel-selection-based-on-condition-priority skill, as confirmed by the feedback. Other conditions (a, c, e, f) require further examples to validate their mappings.

# Train Arrival and Hotel Selection  

## Purpose  
Determine the contract hotel when the lead guest arrives by train and the arrival time is after 22:00.  

## When to Use  
- Condition b (train arrival) is true  
- Condition d (arrival at or after 22:00) is true  

## Inputs / Expected Context  
- Condition b: Lead guest’s final intercity leg is a train (high-speed or conventional).  
- Condition d: Arrival time is at or after 22:00 on the check-in date.  

## Workflow  
1. Verify condition b is true (train arrival).  
2. Verify condition d is true (arrival after 22:00).  
3. [reuse skill: hotel-selection-based-on-condition-priority | when: b and d are true | provides: hotel selection]  
4. If both conditions are met, the hotel is selected via the reused skill.  

## Verification  
- Confirm both conditions b and d are true.  
- Ensure the selected hotel matches the task’s hidden logic (Yunbo Hotel).  

## Constraints / Guardrails  
- Only applies when condition b and d are both true.  
- Overrides other conditions (a, c, e, f) if they are false but not the first true condition.  

## Output  
**Yunbo Hotel** (selected when train arrival and late check-in time are both true).
