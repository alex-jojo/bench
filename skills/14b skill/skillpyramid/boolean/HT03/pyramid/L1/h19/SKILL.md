---
name: HT-ht03-h19
description: |
  **Skill for Instance H19**
---

**Skill for Instance H19**  
Triggers hotel selection evaluation when the lead guest arrives by train (b = true) and the stay includes three consecutive nights (c = true). Delegates to shared condition evaluation logic to determine the correct hotel, avoiding "Songting Hotel" in this configuration.  

**Observations**:  
- **b = true** (high-speed train).  
- **c = true** (three consecutive nights).  
- **e = false** (not a first visit).  
- **d = false** (arrival at 20:30 < 22:00).  
- **a = false** (meeting at 09:30 ≥ 09:00).  
- **f = true** (two travelers).  

**Unresolved Alternatives**:  
- The exact mapping of (b AND c) to a hotel is not confirmed, but "Songting Hotel" is invalid here.  
- Other conditions (e.g., d OR e, a OR f) are false, so the default option is not triggered.  

## Purpose  
Trigger hotel selection evaluation for scenarios where the lead guest arrives by train (b = true) and the stay includes three consecutive nights (c = true).  

## When to Use  
When the lead guest's travel includes a train arrival (b = true) and a three-night stay (c = true), and the task requires selecting the correct hotel based on these conditions.  

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- The shared `condition-evaluation-for-hotel-selection` skill must be available for reuse.  

## Workflow  
1. Confirm that **b = true** (train arrival) and **c = true** (three consecutive nights).  
2. [reuse skill: condition-evaluation-for-hotel-selection | when: (b AND c) | provides: hotel selection based on first true condition].  
3. Verify that the evaluation excludes "Songting Hotel" for this configuration.  

## Verification  
- Confirm that conditions **b** and **c** are true.  
- Ensure the shared evaluation logic is triggered and returns a hotel other than "Songting Hotel".  
- Validate that the evaluation order (a → b → c → d → e → f) is respected.  

## Constraints / Guardrails  
- Only applicable when **b** and **c** are explicitly true.  
- "Songting Hotel" must be excluded for this condition combination.  
- The shared evaluation logic must not be modified or overridden locally.  

## Output  
The hotel selected via shared evaluation logic for the (b AND c) condition, excluding "Songting Hotel".
