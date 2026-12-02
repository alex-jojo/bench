---
name: HT-ht02-h11
description: |
  **Skill Induction:**
---

**Skill Induction:**  
The correct hotel is determined by the first true condition among **a, b, c**. In this case, **condition b** (train arrival) is true, so the hotel is selected based on the lead guest's final intercity leg (train). The user's submission of "Songting Hotel" was incorrect, indicating the correct hotel is not Songting. The answer must be one of the other three hotels (Yunbo, Hechuan, Qinglan), but the specific choice depends on untested factors not explicitly defined in the conditions.  

**Instance-Specific Guidance:**  
- **Condition b** (train arrival) overrides other conditions, but the mapping to hotel names is unclear.  
- The correct hotel is not Songting, but the exact choice among the remaining three requires further constraints not provided in the task.  
- **Unresolved alternatives:** The hotel selection for condition b may depend on local preferences or additional implicit rules not specified.  

# Select Hotel Based on First True Condition

## Purpose
Determine the contract hotel based on the first true condition among a, b, c, d, e, f. If condition a is true, delegate to the specialized skill for meeting before 09:00.

## When to Use
- When the first true condition among a, b, c, d, e, f is evaluated.
- Specifically, when condition a (meeting before 09:00) is true, delegate to the specialized skill.

## Inputs / Expected Context
- Condition a: Meeting starts strictly before 09:00 on the morning after check-in.
- Condition b: Train arrival (overrides other conditions if true).
- Other conditions (c, d, e, f) as defined in the task.

## Workflow
1. Check if condition a is true (meeting starts before 09:00).
2. [reuse skill: select-songting-for-meeting-before-0900 | when: condition a is true | provides: Songting Hotel selection].
3. If condition a is false, evaluate the next true condition (b, c, d, e, f) in sequence.
4. Apply the corresponding hotel selection logic for the first true condition.
5. If no conditions are true, use the default hotel.

## Verification
- Confirm the meeting time is strictly before 09:00 on the day after check-in if condition a is true.
- Ensure no higher-priority condition (b, c, d, e, f) is true and overrides a.
- Validate the hotel selection aligns with the first true condition's logic.

## Constraints / Guardrails
- Only applies when condition a is the first true condition in the evaluation sequence.
- Does not override other conditions if they are true and evaluated first.
- Assumes the meeting time is strictly before 09:00 (not 09:00 or later).
- Condition b (train arrival) takes precedence over other conditions if true.

## Output
Hotel name based on the first true condition (Songting Hotel if condition a is true, otherwise determined by other conditions or default).
