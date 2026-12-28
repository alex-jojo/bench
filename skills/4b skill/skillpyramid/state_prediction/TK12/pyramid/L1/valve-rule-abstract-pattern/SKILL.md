---
name: valve-rule-abstract-pattern
description: |
  A high-level framework for applying valve-specific rules triggered by tank comparisons to predict state transitions, ensuring consistency across lower-level skills.
---

# Valve Rule Abstract Pattern  

## Purpose  
Systematically apply valve-specific rules triggered by tank comparisons to predict state transitions, ensuring consistency across lower-level skills.  

## When to Use  
- When a valve is activated and the comparison between its assigned tanks (e.g., V1: A-B) is determined.  
- When resolving state transitions based on comparison cases (HIGH, EQUAL, LOW).  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D].  
- Active valve (V1, V2, or V3).  
- Comparison case (HIGH, EQUAL, or LOW) between the valve’s assigned tanks.  

## Workflow  
1. **Determine Comparison Case:**  
   - Compare the left and right tanks of the active valve (e.g., A vs. B for V1).  
   - Classify as HIGH (left > right), EQUAL (left = right), or LOW (left < right).  

2. **Apply Valve Rule:**  
   - Retrieve the valve’s fixed delta vector for the determined comparison case.  
   - Apply the delta to all four tanks simultaneously:  
     - `new_A = max(0, A + delta[0])`  
     - `new_B = max(0, B + delta[1])`  
     - `new_C = max(0, C + delta[2])`  
     - `new_D = max(0, D + delta[3])`  

3. **Validate Output:**  
   - Ensure all tank levels are non-negative.  
   - Confirm the delta vector aligns with the valve’s assigned tanks (e.g., V3 affects C and D).  

## Verification  
- Check that the delta vector for the valve and comparison case matches observed patterns in lower-level skills.  
- Validate that all tank updates are applied simultaneously and clamped to zero if negative.  

## Constraints / Guardrails  
- Delta vectors must be derived from the valve’s comparison case and validated by evidence.  
- Unresolved cases (e.g., V2 in HIGH, V3 in LOW) require further testing.  
- Anomalies (e.g., deltas affecting non-assigned tanks) may indicate rule inconsistencies.  

## Output  
A predicted state [A', B', C', D'] after applying the valve’s rule for the given comparison case.
