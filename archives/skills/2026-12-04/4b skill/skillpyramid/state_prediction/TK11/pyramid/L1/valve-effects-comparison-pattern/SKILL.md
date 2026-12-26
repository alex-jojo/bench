---
name: valve-effects-comparison-pattern
description: |
  A high-level skill defining how valve effects are determined by comparisons between assigned tanks.
---

## Purpose  
Generalizes the mechanism where each valve's impact on tanks is determined by the comparison between its assigned pair of tanks (A-B for V1, B-C for V2, C-D for V3).  

## When to Use  
When predicting tank levels after a single valve is opened, based on the comparison between its assigned tanks.  

## Inputs / Expected Context  
- Current water levels for tanks A, B, C, D.  
- The valve to open (V1, V2, or V3).  
- The comparison result between the valve's assigned tanks (HIGH, EQUAL, or LOW).  

## Workflow  
1. Compare the two tanks controlled by the valve (e.g., A-B for V1).  
2. Apply the valve's fixed effect based on the comparison:  
   - **HIGH**: Left tank > Right tank → Specific change (e.g., left decreases, right unchanged).  
   - **EQUAL**: Tanks match → Specific change (e.g., both adjust).  
   - **LOW**: Left tank < Right tank → Specific change (e.g., left increases, right decreases).  
3. Apply changes simultaneously to all affected tanks.  
4. Clamp any resulting tank level below zero to zero.  

## Verification  
- Confirm that the valve's effect aligns with the comparison outcome (e.g., V1's effect for HIGH is consistent across trajectories).  
- Validate that untested cases (e.g., V2's EQUAL behavior) are acknowledged as unresolved.  

## Constraints / Guardrails  
- Changes must be -1, 0, or +1 for each tank.  
- Tank levels cannot drop below zero.  
- Valve effects are fixed per comparison type, not dependent on absolute tank values.  

## Output  
Predicted tank levels after the valve is opened, based on the comparison-driven effect.
