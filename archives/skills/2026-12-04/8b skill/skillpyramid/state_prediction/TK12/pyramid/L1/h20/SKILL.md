---
name: state-prediction-tk12-h20
description: |
  Applies tank comparison adjustments to connected pairs using the shared adjust-left-tank-by-comparison operation
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**  
Apply tank comparison adjustments to connected pairs (A-B, B-C, C-D) using a shared atomic operation for valve effects.

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **Determine the valve and connected pair**:  
   - V1: A-B  
   - V2: B-C  
   - V3: C-D  
2. **Compare the left and right tanks** of the connected pair.  
3. **Invoke the shared adjustment logic** for the left tank based on the comparison:  
   - [reuse skill: adjust-left-tank-by-comparison | when: valve opened | provides: ±1 adjustment to left tank]  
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
