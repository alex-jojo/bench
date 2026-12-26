---
name: HT-ht03-h13
description: |
  Maps condition **b** (train travel) to **Yunbo Hotel** using shared condition evaluation logic.
---

# Hotel Selection for Train Travel (Condition b)

## Purpose  
Select **Yunbo Hotel** when the lead guest's final intercity leg is a train (condition **b** is true), leveraging shared condition evaluation logic.

## When to Use  
When the lead guest's final intercity leg is a train (e.g., high-speed or conventional passenger train) and no higher-priority conditions (a, c, d, e, f) are true.

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- Access to the shared `condition-evaluation-for-hotel-selection` skill.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: ordered condition evaluation]  
2. If condition **b** is true (train travel) and no higher-priority conditions are true, select **Yunbo Hotel**.  

## Verification  
- Confirm the shared condition-evaluation-for-hotel-selection was used.  
- Verify **Yunbo Hotel** is selected only when **b** is true and no earlier conditions (a, c, d, e, f) are true.  

## Constraints / Guardrails  
- Requires use of the shared condition-evaluation-for-hotel-selection skill.  
- **Yunbo Hotel** is only selected when **b** is true and higher-priority conditions are false.  

## Output  
**Yunbo Hotel** if condition **b** is true and no higher-priority conditions are met; otherwise, the result of shared condition evaluation.
