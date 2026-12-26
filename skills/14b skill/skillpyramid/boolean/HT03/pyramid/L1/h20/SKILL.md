---
name: HT-ht03-h20
description: |
  Selects **Yunbo Hotel** when the shared condition-evaluation logic identifies **b** (train travel) as the first true condition, with **c** (three nights) and **d** (arrival after 22:00) also true.
---

# Hotel Selection for HT-ht03-h20

## Purpose  
Select **Yunbo Hotel** when the shared condition-evaluation logic identifies **b** (train travel) as the first true condition, with **c** (three consecutive nights) and **d** (arrival after 22:00) also true in sequence.

## When to Use  
When the lead guest arrives at or after 22:00 on the check-in date (d = true), stays for three consecutive nights (c = true), and uses a train for the final intercity leg (b = true).

## Inputs / Expected Context  
- A business trip itinerary with explicit values for conditions a-f.  
- [reuse skill: condition-evaluation-for-hotel-selection | when: conditions a-f evaluated in order | provides: first true condition's hotel mapping]

## Workflow  
1. [reuse skill: condition-evaluation-for-hotel-selection | when: conditions a-f evaluated in order | provides: first true condition's hotel mapping]  
2. If the evaluation identifies **b** (train travel) as the first true condition, and **c** (three nights) and **d** (arrival after 22:00) are also true, select **Yunbo Hotel**.  
3. If the evaluation does not identify this combination, apply the default hotel selection.

## Verification  
- Confirm the shared condition-evaluation logic was used to determine the hotel.  
- Verify **Yunbo Hotel** was selected only when **b** (train travel) was the first true condition, with **c** and **d** also true.

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order a → b → c → d → e → f.  
- **Yunbo Hotel** is only selected if **b** is the first true condition and **c**/**d** are also true.  

## Output  
**Yunbo Hotel** if the evaluation identifies **b** (train travel) as the first true condition with **c** and **d** also true; otherwise, the default hotel.
