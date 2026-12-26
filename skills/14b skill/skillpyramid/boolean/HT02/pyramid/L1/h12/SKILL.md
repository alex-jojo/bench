---
name: HT-ht02-h12
description: |
  **Provisional Skill for Instance H12**
---

# Provisional Skill for Instance H12  

## Purpose  
Delegate hotel selection to the core condition evaluation framework while applying instance-specific constraints for late arrivals and first-time visitors.  

## When to Use  
When processing a business trip itinerary where the lead guest has a late arrival (d = true) and is visiting the destination for the first time (e = true), requiring verification of hotel policies.  

## Inputs / Expected Context  
- Boolean status of conditions a through f  
- Evidence of specific condition states (e.g., e = true, d = true)  
- Unconfirmed hotel alternatives requiring validation  

## Workflow  
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]  
2. Map the first true condition to the corresponding contract hotel based on predefined instance-specific associations.  
3. Apply instance-specific constraints:  
   - If e = true (first visit) and d = true (arrival after 22:00), verify the selected hotel supports late check-in and flexible policies.  
   - Confirm the hotel aligns with the lead guest's travel mode (b = false) and group size (f = false).  

## Verification  
Confirm that:  
- The core evaluation logic was invoked with correct condition states.  
- The selected hotel accommodates late arrivals and first-time visitors.  
- Unresolved mappings are documented for further validation.  

## Constraints / Guardrails  
- Do not assume hotel mappings; rely on instance-specific associations.  
- Document unresolved cases where condition-to-hotel mappings are ambiguous.  

## Output  
The name of the contract hotel selected via condition evaluation, with unresolved alternatives noted for review.
