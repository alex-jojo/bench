---
name: state-prediction-tk12-h04
description: |
  Skill: Valve Behavior Based on Tank Comparison with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Comparison

**Purpose**  
Predict tank levels after opening a single valve (V1, V2, or V3) based on comparative adjustments between connected tanks. This skill reuses a standardized adjustment mechanism for consistent behavior.

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks (A-B, B-C, C-D) determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **Determine the connected pair** based on the valve:  
   - V1: A-B  
   - V2: B-C  
   - V3: C-D  
2. **Compare the left and right tanks** (as assigned by the valve).  
3. **Adjust the left tank** using the shared comparison logic:  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: comparison result | provides: ±1 adjustment]
   ```  
4. **Clamp tank levels** to ≥0 if negative.  
5. **Leave the right tank unchanged**.  

**Verification**  
- Confirm the left tank is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
