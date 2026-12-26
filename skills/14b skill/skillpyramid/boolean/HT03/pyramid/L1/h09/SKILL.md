---
name: HT-ht03-h09
description: |
  Selects Songting Hotel when condition a (early meeting) is the first true condition, using shared evaluation logic.
---

# Hotel Selection for Instance H09

## Purpose  
Select **Songting Hotel** when condition **a** (early meeting) is the first true condition in the ordered sequence, using the shared condition evaluation framework.

## When to Use  
When the lead guest's first meeting starts before 09:00 (a = true) and no earlier conditions (a-f) were true in the evaluation sequence.

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- The shared condition-evaluation-for-hotel-selection skill must be available.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: condition a is true | provides: hotel selection based on ordered condition evaluation]  
2. If the evaluation confirms **a** is the first true condition, **Songting Hotel** is selected.  

## Verification  
- Confirm that condition **a** was the first true condition in the ordered sequence.  
- Ensure the shared evaluation logic correctly identified **a** as the trigger.  

## Constraints / Guardrails  
- Only applies when **a** is the first true condition in the sequence.  
- Does not override mappings for other conditions (e.g., **b**, **d**, **e**) handled by other skills.  

## Output  
**Songting Hotel** if condition **a** is the first true condition; otherwise, the result from the shared evaluation logic.
