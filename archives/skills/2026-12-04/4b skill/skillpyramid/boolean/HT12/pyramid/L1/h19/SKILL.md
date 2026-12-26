---
name: HT-ht12-h19
description: |
  Selects Songting Hotel when conditions d (arrival after 22:00) and c (three-night stay) are true, with lead guest traveling alone.
---

# HT-ht12-h19

## Purpose  
Select Songting Hotel when the lead guest arrives after 22:00 on check-in date and has a three-night stay, provided the lead guest is traveling alone.

## When to Use  
- When evaluating hotel selection based on arrival time and stay duration.  
- When the lead guest is traveling alone (f is false).  

## Inputs / Expected Context  
- Conditions (a, b, c, d, e, f): Boolean values indicating whether specific criteria are met.  
- Default hotel: The fallback option when no conditions are true.  

## Workflow  
1. [reuse skill: ConditionEvaluator | when: conditions a-f are evaluated | provides: hotel selection based on first true condition]  
2. If the first true condition is **d** (arrival after 22:00) and **c** (three-night stay) are both true, and **f** (at least two people) is false, select **Songting Hotel**.  
3. If no conditions are met, use the default hotel (e.g., Qinglan Hotel).  

## Verification  
- Confirm that the hotel matches the first true condition in the priority order.  
- Validate that the default is used only when all conditions are false.  

## Constraints / Guardrails  
- Conditions must be evaluated strictly in the order: a → b → c → d → e → f.  
- The default hotel is only applicable when no conditions are true.  
- Specific condition rules (e.g., train arrival for condition b) are implemented in lower-level skills.  

## Output  
A hotel selected based on the first true condition (a, b, c, d, e, f) in priority order, or the default hotel if no conditions are met.
