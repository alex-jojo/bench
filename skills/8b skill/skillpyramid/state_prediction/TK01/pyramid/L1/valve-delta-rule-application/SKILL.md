---
name: valve-delta-rule-application
description: |
  Abstract skill for applying delta vectors to tanks based on valve comparison cases
---

# Valve Delta Rule Application Framework

## Purpose
Apply fixed delta vectors to all four tanks simultaneously when a valve is opened, based on the comparison case (HIGH, EQUAL, LOW) between its connected tanks. This skill abstracts the common pattern across all lower-level valve rule implementations.

## When to Use
- When a valve (V1, V2, or V3) is specified to open
- When the comparison case between its connected tanks is determined
- When applying delta vectors to all four tanks simultaneously

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Specified valve (V1, V2, or V3)
- Comparison case (HIGH, EQUAL, LOW) derived from the valve's connected tanks

## Workflow
1. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right  

2. **Retrieve Delta Vector**:  
   - Fetch the fixed delta vector for the specified valve and comparison case from the corresponding lower-level skill (e.g., `state-prediction-tk01-h01` for V1-HIGH).  

3. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `[A', B', C', D'] = [max(0, A + delta[0]), max(0, B + delta[1]), max(0, C + delta[2]), max(0, D + delta[3])]`  

## Verification
- Confirm the delta vector matches the expected pattern for the valve and comparison case  
- Ensure all tank levels are non-negative after applying deltas  

## Constraints / Guardrails
- Delta vectors are defined per valve and comparison case in lower-level skills  
- Clamping to zero is mandatory for any negative result  
- This skill does not define delta vectors itself; it delegates to specific valve rules  

## Output
- Updated tank levels [A', B', C', D'] after applying the valve's delta vector
