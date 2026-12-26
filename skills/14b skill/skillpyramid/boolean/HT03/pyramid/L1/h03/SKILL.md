---
name: HT-ht03-h03
description: |
  Corrective Skill for Instance H03 with condition evaluation reuse
---

# Corrective Skill for Instance H03

## Purpose  
Determine the correct hotel for a business trip itinerary by reusing the shared condition evaluation logic, specifically addressing cases where conditions d (arrival after 22:00) and e (first visit) are true and prior selection of Songting Hotel was incorrect.

## When to Use  
When evaluating a trip where the lead guest arrives after 22:00 on the check-in date (d = true) and this is their first visit to the destination (e = true), and the initial selection of Songting Hotel was incorrect.

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- The lead guest's arrival time (d = true) and first-time visit status (e = true).  
- Prior incorrect selection of Songting Hotel for this condition combination.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]  
2. Confirm that the shared evaluation logic correctly identifies the first true condition in the sequence a → b → c → d → e → f.  
3. Verify that when conditions d and e are true, the shared logic maps to a hotel other than Songting Hotel (e.g., Yunbo, Hechuan, or Qinglan).  
4. Apply the hotel selected by the shared evaluation process, ensuring it aligns with the observed error in this instance.  

## Verification  
- Confirm that the shared condition evaluation logic was used in order a → b → c → d → e → f.  
- Verify that the first true condition (d and e) maps to a hotel other than Songting Hotel.  
- Ensure the default hotel is only used when all conditions are false.  

## Constraints / Guardrails  
- The shared evaluation logic must be applied strictly in the order of conditions a through f.  
- The incorrect mapping of Songting Hotel for d and e must be resolved through the shared skill's condition-hotel mappings.  
- No local overrides to the shared evaluation logic are allowed.  

## Output  
The hotel selected by the shared condition evaluation logic, which for this instance excludes Songting Hotel when conditions d and e are true.
