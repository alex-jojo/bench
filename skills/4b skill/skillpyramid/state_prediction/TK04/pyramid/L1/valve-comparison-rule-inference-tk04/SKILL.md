---
name: valve-comparison-rule-inference-tk04
description: |
  **Abstract Skill: Valve Comparison Rule Inference for Tank System**
---

## Purpose  
A high-level pattern for inferring delta vectors based on valve comparisons (HIGH/EQUAL/LOW) across three valves, enabling state prediction for a tank system with four tanks.

## When to Use  
- When a valve is opened and its comparison case (HIGH/EQUAL/LOW) must be determined based on tank levels.  
- When delta vectors for valve operations are derived from comparison cases, requiring a unified abstraction of rule-based state transitions.  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D].  
- Specified valve (V1, V2, or V3).  
- Comparison case (HIGH, EQUAL, or LOW) derived from the before state.  

## Workflow  
1. **Determine Comparison Case**:  
   - For the specified valve, compare the assigned tanks (e.g., V1: A/B, V2: B/C, V3: C/D).  
   - Use HIGH if the left tank > right, EQUAL if equal, and LOW if left < right.  

2. **Retrieve Delta Vector**:  
   - Apply the valve’s rule table to the comparison case.  
   - Delta vectors are derived from lower-level skills (e.g., `state-prediction-tk04-h01`–`h20`) for specific valve-comparison pairs.  

3. **Apply Delta to Tanks**:  
   - Update all four tanks using the delta vector:  
     `next_state[i] = max(0, before[i] + delta[i])`.  

4. **Clamp Negative Values**:  
   - Ensure no tank level drops below zero.  

## Verification  
- Confirm that delta vectors align with the valve’s comparison case and tank assignments.  
- Validate that the resulting tank levels match expected patterns from lower-level skills.  

## Constraints / Guardrails  
- Delta vectors must be derived from tested comparison cases in lower-level skills.  
- Unresolved cases (e.g., untested valve-comparison pairs) remain unverified and require additional data.  
- The process assumes consistent rule application across all valves and comparison cases.  

## Output  
Updated tank levels [A, B, C, D] after applying the delta vector for the specified valve and comparison case.
