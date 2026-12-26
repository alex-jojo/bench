---
name: state-prediction-tk12-h03
description: |
  Skill: Valve Action Rules for Tank Level Changes using shared adjustment logic
---

### Skill: Valve Action Rules for Tank Level Changes

**Purpose**  
Apply standardized tank comparison adjustment logic to valve actions based on the connected pair (A-B, B-C, C-D) and comparison result (HIGH, EQUAL, LOW).

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **Determine the connected pair** based on the valve:  
   - V1 → A-B  
   - V2 → B-C  
   - V3 → C-D  
2. **Compare the left and right tanks** of the connected pair (e.g., A-B for V1).  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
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
