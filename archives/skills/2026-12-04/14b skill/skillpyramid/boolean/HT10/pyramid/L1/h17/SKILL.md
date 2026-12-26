---
name: HT-ht10-h17
description: |
  **Provisional Skill for Instance H17 (Delegated to Condition Evaluation Logic)**
---

# Provisional Skill for Instance H17  

## Purpose  
Define the hotel selection rule for when condition **b AND c** (train arrival + 3 consecutive nights) is true, delegating evaluation to the shared condition-evaluation-logic framework.  

## When to Use  
When processing a business trip itinerary where the lead guest arrives by train and the booking covers at least three consecutive nights.  

## Inputs / Expected Context  
- Trip itinerary details (arrival mode, check-in date/time, booking duration)  
- Predefined hotel options: Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel  
- [reuse skill: condition-evaluation-logic | when: ordered condition checks | provides: hotel selection based on first true condition]  

## Workflow  
1. Delegate to **condition-evaluation-logic** to evaluate conditions **a → b → c → d → e → f** in sequence.  
2. If **b (train arrival)** and **c (3 consecutive nights)** are both true, the evaluation logic will select **Songting Hotel** as per this skill's rule.  
3. If no conditions are true, the default hotel (**Qinglan Hotel**) is selected.  

## Verification  
Confirm that **Songting Hotel** is selected when **b AND c** are true, and that the evaluation logic correctly overrides defaults. Validate against trip data where **b = true** (train), **c = true** (3 nights), and other conditions are explicitly false.  

## Constraints / Guardrails  
- Only applies when **b AND c** are explicitly true.  
- Must not conflict with earlier conditions in the evaluation sequence (e.g., **a** or **d**).  
- Default hotel is used only if all conditions are false.  

## Output  
**Songting Hotel** when **b AND c** are true; otherwise, the hotel selected by the condition-evaluation-logic framework.
