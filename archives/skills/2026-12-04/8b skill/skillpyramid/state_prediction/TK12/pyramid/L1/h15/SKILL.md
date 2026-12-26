---
name: state-prediction-tk12-h15
description: |
  Skill: Valve Impact Based on Tank Comparison with Reused Adjustment Logic
---

# Skill: Valve Impact Based on Tank Comparison

## Purpose
Determine the effect of opening a valve (V1, V2, or V3) on tank levels by comparing connected tanks and applying a standardized adjustment rule through a reusable atomic skill.

## When to Use  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

## Inputs / Expected Context  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  

## Workflow  
1. **Determine the connected tank pair** based on the valve:  
   - V1 → A-B  
   - V2 → B-C  
   - V3 → C-D  
2. **Compare the left and right tanks** of the connected pair:  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
3. **Apply the adjustment** using the shared atomic skill:  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: valve opened | provides: left tank adjustment]
   ```  
4. **Clamp tank levels** to ≥0 if negative.  

## Verification  
- Confirm the left tank is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

## Constraints / Guardrails  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

## Output  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
