---
name: ordered-condition-hotel-selection
description: |
  Abstract pattern for hotel selection based on ordered evaluation of trip metadata conditions
---

# Ordered Condition Hotel Selection  

## Purpose  
Define a structured evaluation process for selecting a contract hotel by sequentially checking conditions (a-f) and applying the first matching rule.  

## When to Use  
When selecting a hotel for a business trip based on metadata including arrival time, travel method, meeting schedule, visit status, stay duration, and group size.  

## Inputs / Expected Context  
- Trip metadata with six boolean conditions:  
  a = Meeting starts before 09:00 on morning after check-in  
  b = Final intercity leg is a train (not bus/flight/car)  
  c = Booking covers ≥3 consecutive nights  
  d = Arrival ≥22:00 on check-in date  
  e = First visit to destination city  
  f = ≥2 travelers including lead guest  

## Workflow  
1. Evaluate conditions in strict priority order: a → b → c → d → e → f  
2. For each condition:  
   a. Check if the condition is true based on trip metadata  
   b. If true, apply the corresponding hotel selection rule  
3. If no condition is true, apply the default hotel selection  

## Verification  
Confirm the selected hotel matches the first true condition in the ordered sequence. Validate against known mappings between conditions and hotels.  

## Constraints / Guardrails  
- Conditions must be evaluated in the exact specified order  
- Each condition must be explicitly defined as true/false based on trip metadata  
- Default hotel applies only when all conditions are false  

## Output  
A contract hotel selected based on the first true condition in the ordered evaluation sequence, or the default if no conditions apply.
