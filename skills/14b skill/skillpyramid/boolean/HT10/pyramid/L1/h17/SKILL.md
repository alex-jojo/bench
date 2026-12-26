---
name: HT-ht10-h17
description: |
  Selects the contract hotel based on the combined condition **e AND f** (first visit + ≥2 travelers), delegating evaluation to a shared atomic skill.
---

# Hotel-Selector-for-e-AND-f

## Purpose  
Determine the contract hotel when the lead guest is visiting the destination for the first time **(e = true)** and the trip includes at least two travelers **(f = true)**, using a reusable condition-evaluation framework.

## When to Use  
- When **e = true** and **f = true** (first visit + ≥2 travelers).  
- When the trip itinerary requires prioritizing hotels based on specific conditions.  

## Inputs / Expected Context  
- The condition **e AND f** to evaluate.  
- The hotel mapped to this condition (determined by the shared skill).  
- The full set of conditions (a-f) for fallback logic if **e AND f** is false.  

## Workflow  
1. [reuse skill: single-condition-hotel-selector | when: e AND f | provides: hotel selection]  
   - Evaluate whether **e = true** and **f = true**.  
   - If true, select the hotel mapped to this condition (e.g., Qinglan Hotel, corrected from prior error).  
2. If **e AND f** is false, defer to fallback logic:  
   - Evaluate **b AND c** (train + 3 nights) or **d** (arrival ≥22:00).  
   - Use the shared skill to select the hotel for the triggered condition.  

## Verification  
- Confirm **e = true** and **f = true** for the primary condition.  
- Validate that the selected hotel aligns with the corrected mapping (not Qinglan in this case).  
- Ensure fallback conditions are evaluated in the correct order.  

## Constraints / Guardrails  
- The shared skill must be called with **e AND f** as a single condition.  
- This skill does not handle scenarios where multiple fallback conditions are true.  

## Output  
- The specific hotel (e.g., Qinglan Hotel, corrected) when **e AND f** is true; otherwise, the hotel determined by the first true fallback condition.
