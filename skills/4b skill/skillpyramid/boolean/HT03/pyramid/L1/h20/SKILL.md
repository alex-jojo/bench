---
name: HT-ht03-h20
description: |
  **Skill:**
---

**Skill:**  
When the lead guest travels by train (condition b is true), the contract hotel is determined via the train-arrival-hotel-selection process.

**Instance-Specific Guidance:**  
- **Condition b** (train) is true, so the hotel is selected based on the shared logic.  
- **Conditions a, c, d, e, f** are false or irrelevant in this case.  
- **Unresolved Alternative:** If the lead guest traveled by flight (condition b false), the hotel selection might depend on other conditions (e.g., arrival time or meeting time).  

**Supporting Trajectory ID:** H20.

# HT-ht03-h20

## Purpose
Determine the contract hotel when the lead guest's final intercity leg is a train, delegating to the shared logic for train arrivals.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Other conditions (a, c, d, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on condition b]
3. If other conditions (a, c, d, e, f) are also true, evaluate them in order but condition b takes precedence.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.

## Output
[reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on condition b]
