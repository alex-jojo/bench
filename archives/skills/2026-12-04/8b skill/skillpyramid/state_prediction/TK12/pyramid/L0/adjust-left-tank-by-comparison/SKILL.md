---
name: adjust-left-tank-by-comparison
description: |
  Adjusts the left tank of a connected pair (A-B, B-C, C-D) by ±1 based on comparison between left and right tanks (HIGH, EQUAL, LOW).
---

### Skill: Tank Comparison Adjustment

**Purpose**  
Adjust the left tank (A/B/C) of a connected pair (V1: A-B, V2: B-C, V3: C-D) by ±1 based on the comparison between the left and right tanks (HIGH, EQUAL, LOW). 

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between the connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **Compare the left and right tanks** of the connected pair (e.g., A-B for V1).  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
2. **Adjust the left tank** based on the comparison:  
   - **HIGH**: Decrease left tank by 1.  
   - **EQUAL**: No change.  
   - **LOW**: Increase left tank by 1.  
3. **Clamp tank levels** to ≥0 if negative.  
4. **Leave the right tank unchanged**.  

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

[reuse skill: adjust-left-tank-by-comparison | when: tank comparison adjustment | provides: left tank modification logic]
