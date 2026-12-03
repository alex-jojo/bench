---
name: state-prediction-tk12-h06
description: |
  Skill: Valve Effects Based on Comparison with Reuse
---

### Skill: Valve Effects Based on Comparison

**Purpose**  
Apply tank adjustment rules for valve openings using a shared comparison-based adjustment mechanism.

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  

**Workflow**  
1. **Determine the connected pair** based on the valve:  
   - V1 → A and B  
   - V2 → B and C  
   - V3 → C and D  
2. **Call [reuse skill: adjust-left-tank-by-comparison | when: valve opened | provides: left tank adjustment] with the current levels and the specified valve.**  
   - The shared skill handles the comparison logic and adjustment based on the comparison result.  
3. **Clamp tank levels** to ≥0 if negative.  
4. **Return the updated levels** of the four tanks in [A, B, C, D] order.  

**Verification**  
- Confirm the left tank of the connected pair is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
