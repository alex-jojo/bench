---
name: hotel-selection-ordered-condition-evaluation
description: |
  Abstract pattern for selecting a contract hotel by sequentially evaluating six conditions (a → b → c → d → e → f) and applying the first true condition, with a default fallback when all conditions are false.
---

# Hotel Selection Ordered Condition Evaluation Pattern  

## Purpose  
Define the high-level procedural schema for selecting a contract hotel by evaluating conditions in a strict order (a → b → c → d → e → f) and applying the first true condition, with a default fallback when all conditions are false.  

## When to Use  
When determining which hotel to select from four options (Songting, Yunbo, Hechuan, Qinglan) based on a structured evaluation of conditions related to arrival time, travel mode, visit status, group size, and meeting schedules.  

## Inputs / Expected Context  
- A business trip itinerary with:  
  - Check-in date and arrival time  
  - Meeting schedule (start time after check-in)  
  - Travel mode for the lead guest’s final intercity leg  
  - Visit status (first-time visitor or not)  
  - Number of travelers (group size)  
  - Duration of stay (consecutive nights)  

## Workflow  
1. **Evaluate Condition a**: Check if the first meeting after check-in starts strictly before 09:00. If true, select the associated hotel.  
2. **If a is false**, evaluate **Condition b**: Check if the lead guest’s final intercity leg is a train (high-speed or conventional). If true, select the associated hotel.  
3. **If b is false**, evaluate **Condition c**: Check if the booking includes at least three consecutive nights. If true, select the associated hotel.  
4. **If c is false**, evaluate **Condition d**: Check if the arrival time is at or after 22:00 on the check-in date. If true, select the associated hotel.  
5. **If d is false**, evaluate **Condition e**: Check if this is the lead guest’s first visit to the destination. If true, select the associated hotel.  
6. **If e is false**, evaluate **Condition f**: Check if at least two people are on the trip (including the lead guest). If true, select the associated hotel.  
7. **If all conditions are false**, apply the default hotel selection.  

## Verification  
- Confirm that conditions were evaluated in the strict order a → b → c → d → e → f.  
- Ensure the first true condition’s associated hotel was selected, or the default if all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated in the specified order; no shortcuts or reordering.  
- The default hotel is used **only** when all six conditions are false.  
- Specific hotel mappings for each condition are defined in lower-level skills (e.g., HT-ht03-h01, HT-ht03-h02).  

## Output  
A contract hotel selected based on the first true condition in the ordered sequence (a → b → c → d → e → f), or the default hotel if no conditions are met.
