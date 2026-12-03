---
name: state-prediction-tk12-h07
description: |
  Skill: Valve Behavior Rules Based on Comparison with Reused Adjustment Logic
---

### Skill: Valve Behavior Rules Based on Comparison with Reused Adjustment Logic

**Purpose**  
Apply comparison-based adjustments to tanks connected by valves (V1: A-B, V2: B-C, V3: C-D) using a reusable atomic operation.

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  

**Workflow**  
1. **Determine the valve to open** (V1, V2, or V3).  
2. **Identify the connected tank pair**:  
   - V1: A and B  
   - V2: B and C  
   - V3: C and D  
3. **Compare the left and right tanks** of the pair (e.g., A-B for V1).  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
4. **Delegate adjustment to reusable operation**:  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: comparison result | provides: ±1 adjustment]
   ```  
5. **Clamp tank levels** to ≥0 if negative.  
6. **Leave the right tank unchanged**.  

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
