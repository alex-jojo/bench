---
name: HT-ht03-h08
description: |
  **Skill:**
---

**Skill:**  
When the lead guest's final intercity leg is a train (condition **b** is true), the hotel is **Songting Hotel**. This is confirmed by the example where the lead guest took a high-speed train, triggering condition **b**, and the correct hotel was **Songting Hotel**.  

**Instance-Specific Guidance:**  
- **Condition b** (train) overrides other conditions in this case.  
- **Condition e** (first visit) and **f** (at least two people) are irrelevant here since the lead guest is alone.  
- **Condition d** (arrival after 22:00) is false, but **condition b** takes precedence.  

**Unresolved Alternatives:**  
- If the lead guest arrived by flight or coach (where **b** is false), the hotel selection might depend on other conditions (e.g., **d** or **e**).  
- The example does not clarify how **condition e** (first visit) or **condition d** (arrival time) would influence the hotel choice in other scenarios.  

**Note:** This conclusion is based on the single example provided and may not generalize to all cases. Further observations are needed to confirm rules for other conditions.

# Train Arrival Hotel Selection

## Purpose
Determines the hotel based on the lead guest's train arrival (condition b) when it is the first true condition.

## When to Use
- When the lead guest's final intercity leg is a train (condition b is true).
- When condition b is the first true condition among a, b, c, or d.

## Inputs / Expected Context
- Condition b (train arrival) is true.
- Other conditions (a, c, d, e, f) are false or irrelevant.

## Workflow
1. Check if condition b (train arrival) is true.
2. [reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection]
3. If other conditions (a, c, d, e, f) are also true, evaluate them in order but condition b takes precedence.

## Verification
- Confirm that condition b is true and is the first true condition.
- Ensure the selected hotel aligns with the first true condition.

## Constraints / Guardrails
- Only applies when condition b is true and is the first true condition.
- Does not override other conditions if they are also true but not evaluated first.

## Output
[reuse skill: train-arrival-songting-selection | when: condition b is true | provides: hotel selection based on first true condition]
