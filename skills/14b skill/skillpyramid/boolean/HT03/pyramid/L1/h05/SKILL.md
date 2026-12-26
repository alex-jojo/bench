---
name: HT-ht03-h05
description: |
  Overrides Qinglan Hotel selection when conditions d and c are both true using shared condition evaluation logic.
---

# Hotel Selection Override for Instance H05  

## Purpose  
Ensure Qinglan Hotel is not selected when the lead guest arrives after 22:00 on check-in date (d = true) **and** the stay includes three consecutive nights (c = true), using the shared condition evaluation framework.  

## When to Use  
When evaluating hotel selection for instance H05, after using the shared condition evaluation logic but before finalizing the result.  

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- A list of hotel options (Songting, Yunbo, Hechuan, Qinglan).  
- The result of the shared condition evaluation for hotel selection.  

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: evaluating conditions a-f | provides: hotel selection based on first true condition]  
2. If the evaluation result is **Qinglan Hotel** **and** both **d = true** (arrival after 22:00) **and** **c = true** (three consecutive nights), override the result to select a different hotel (Songting, Yunbo, or Hechuan).  
3. Finalize the hotel selection based on the adjusted result.  

## Verification  
- Confirm the shared condition evaluation was performed correctly.  
- Verify that Qinglan Hotel is excluded when d and c are both true.  

## Constraints / Guardrails  
- This override only applies to instance H05.  
- The default hotel selection is used if all conditions are false.  

## Output  
The hotel selected after applying the override rule (if applicable) or the default hotel.
