---
name: HT-ht11-h16
description: |
  **Skill:**
---

**Skill:**  
[reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition b is true | provides: Hechuan Hotel selection for train arrival or three-night stay]

**Explanation:**  
In the example, the lead guest traveled by high-speed train (a train), triggering **condition b** (true). Since **condition b** is the first true condition, the hotel is selected as **Hechuan Hotel**. This aligns with the feedback that the submission was correct.  

**Untested Possibility:**  
If **condition b** is false (e.g., the lead guest traveled by coach, flight, or car), the hotel selection would depend on subsequent conditions (e.g., **condition a**, **condition c**, or the default).  

**Instance-Specific Guidance:**  
- **Condition b** is critical for train travel.  
- **Condition d** (arrival at or after 22:00) is not the first true condition in this case but is relevant if **condition b** is false.  
- **Condition e** (first visit) and **condition f** (multiple guests) are not directly tied to the hotel selection in this scenario.  

**Alternative Explanation:**  
The example confirms that **Hechuan Hotel** is the correct choice when **condition b** is true. Other conditions (e.g., **condition d**) may influence the selection in different scenarios, but they are not the first true condition here.

# Hechuan Hotel Selection Based on Condition b

## Purpose  
Selects the Hechuan Hotel when the booking meets condition b (lead guest's final intercity leg is a train).  

## When to Use  
- Condition b (lead guest's final intercity leg is a train) is true.  

## Inputs / Expected Context  
- Condition b (boolean): Whether the lead guest's final intercity leg is a train.  
- Condition c (boolean): Whether the booking covers at least three consecutive nights.  

## Workflow  
1. Check if condition b is true.  
2. [reuse skill: hechuan-hotel-selection-based-on-c-or-b | when: condition b is true | provides: Hechuan Hotel selection for train arrival or three-night stay]  
3. If condition c is true, select Hechuan Hotel.  
4. If condition c is false but condition b is true, select Hechuan Hotel.  
5. If neither condition is true, default to other hotel selection rules.  

## Verification  
- Confirm that condition b is true.  
- Ensure the hotel selection aligns with the first true condition in the ordered evaluation.  

## Constraints / Guardrails  
- Only applies when condition b is true.  
- Does not override other conditions (e.g., condition a, d, e, f) if they are also true.  
- Assumes the first true condition in the ordered evaluation is condition b.  

## Output  
The contract hotel is **Hechuan Hotel**.
