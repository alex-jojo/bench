---
name: hotel-selection-condition-evaluator
description: |
  **Evaluate ordered conditions to select a contract hotel based on lead guest's trip attributes**
---

# Hotel Selection Condition Evaluator  

## Purpose  
Determine the correct contract hotel by evaluating six trip attributes (a-f) in a predefined order, selecting the first true condition and mapping it to a specific hotel using lower-level skills.  

## When to Use  
When a company needs to select a hotel for a business trip based on the lead guest's arrival time, first-time visit status, intercity transport type, stay duration, meeting schedule, and group size.  

## Inputs / Expected Context  
- Six boolean facts (a-f) derived from the trip itinerary:  
  - **a**: Meeting starts strictly before 09:00 on the morning after check-in  
  - **b**: Lead guest's final intercity leg is a train (not bus/flight/car)  
  - **c**: Booking covers at least three consecutive nights  
  - **d**: Arrival at or after 22:00 on check-in date  
  - **e**: Lead guest's first visit to destination city  
  - **f**: At least two people on the trip (including lead guest)  
- Four available hotels: Hechuan, Yunbo, Qinglan, Songting  

## Workflow  
1. **Evaluate conditions in the predefined order**: a → b → c → d → e → f.  
2. **Check each condition** using the trip itinerary data.  
3. **Select the first true condition** and delegate to the corresponding lower-level skill to determine the hotel (e.g., a → HT-ht11-h04, d → HT-ht11-h07, e → HT-ht11-h01).  
4. **If all conditions are false**, apply the default hotel selection rule (defined by lower-level skills).  

## Verification  
- Confirm that conditions are evaluated in the correct order (a → b → c → d → e → f).  
- Verify that the first true condition is correctly identified and mapped to the appropriate hotel via lower-level skills.  
- Ensure no conditions are skipped or evaluated out of sequence.  

## Constraints / Guardrails  
- All six facts (a-f) must be used exactly once across the three conditions.  
- The default hotel is used only when all conditions are false.  
- Hotel mappings to conditions are determined by lower-level skills (e.g., a → Hechuan, d → Yunbo, e → Hechuan).  

## Output  
- A selected hotel (Hechuan, Yunbo, Qinglan, or Songting) based on the first true condition in the ordered evaluation sequence.  

```text  
[reuse skill: HT-ht11-h01 | when: e = true | provides: hotel selection for first-time visits]  
[reuse skill: HT-ht11-h04 | when: a = true | provides: hotel selection for early meetings]  
[reuse skill: HT-ht11-h07 | when: d = true | provides: hotel selection for late arrivals]  
```
