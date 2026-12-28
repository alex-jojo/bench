---
name: valve-driven-tank-level-prediction
description: |
  **Valve-Driven Tank Level Prediction**
---

## Purpose  
A generalized skill for modeling valve effects on tank levels by comparing assigned tank pairs and applying delta vectors based on comparison outcomes.  

## When to Use  
When predicting tank levels after valve operations, where each valve affects two tanks based on their comparison (HIGH, EQUAL, LOW) and applies delta vectors to all four tanks simultaneously.  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Active valve (V1: A/B, V2: B/C, V3: C/D)  
- Comparison between the two tanks controlled by the valve (HIGH, EQUAL, LOW)  

## Workflow  
1. **Compare Assigned Tanks**: Determine the comparison (HIGH, EQUAL, LOW) between the two tanks controlled by the valve.  
2. **Retrieve Delta Vector**: Use the valve’s rules to get the delta vector for the comparison case.  
3. **Apply Delta**: Update all four tanks using the delta vector: `next_state[i] = max(0, before[i] + delta[i])`.  
4. **Clamp to Zero**: Ensure no tank level drops below zero.  

## Verification  
- Check that delta vectors align with observed trajectories for tested cases.  
- Confirm that the workflow produces consistent results across all lower-level skills.  

## Constraints / Guardrails  
- Delta vectors must be -1, 0, or +1 for each tank.  
- Clamping to zero is enforced after applying deltas.  
- Only the specified valve is active; others are inactive.  

## Output  
Predicted tank levels [A, B, C, D] after applying the valve’s delta vector based on the comparison case.
