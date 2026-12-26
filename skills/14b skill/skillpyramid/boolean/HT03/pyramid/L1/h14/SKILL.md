---
name: HT-ht03-h14
description: |
  **Scenario-Specific Hotel Selection Rule with Reuse:**
---

When the lead guest's final intercity leg is a train (b = true) and all other conditions (a, c, d, e, f) are false, the hotel selection must exclude Qinglan Hotel. This is resolved through the shared condition evaluation logic, which ensures the correct hotel is selected based on the ordered condition check and post-processing exclusion.

# Scenario-Specific Hotel Selection for Train Travel with Reuse  

## Purpose  
Determine the correct hotel for cases where the lead guest's final intercity leg is a train (b = true) and all other conditions (a, c, d, e, f) are false, ensuring Qinglan Hotel is excluded via post-processing.  

## When to Use  
When the lead guest's final intercity travel is by train (b = true), and conditions a, c, d, e, f are all false.  

## Inputs / Expected Context  
- A business trip itinerary where the lead guest's final intercity leg is a train (b = true).  
- All other conditions (a, c, d, e, f) are explicitly false.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: ordered condition check | provides: hotel selection based on first true condition].  
2. Ensure the selected hotel is not Qinglan Hotel.  

## Verification  
- Confirm that the shared condition evaluation logic was triggered and returned a hotel.  
- Verify that Qinglan Hotel was excluded as the result.  

## Constraints / Guardrails  
- This rule only applies when b = true and a, c, d, e, f are false.  
- The exclusion of Qinglan Hotel is specific to this scenario.  

## Output  
The hotel selected by the condition evaluation logic, which must not be Qinglan Hotel.
