---
name: state-prediction-tk12-h17
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Purpose**  
Apply tank comparison adjustments for specific valves (V1, V3) using a reusable atomic operation.  

**When to Use**  
- When a valve (V1, V3) is opened exactly once.  
- When the comparison between connected tanks determines the adjustment.  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

**Workflow**  
1. **For Valve V1 (A and B):**  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: V1 opened | provides: left tank adjustment]
   ```  
   - Compare A and B.  
   - Adjust A based on comparison:  
     - **HIGH (A > B):** Decrease A by 1.  
     - **EQUAL (A == B):** No change.  
     - **LOW (A < B):** Increase A by 1.  

2. **For Valve V3 (C and D):**  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: V3 opened | provides: left tank adjustment]
   ```  
   - Compare C and D.  
   - Adjust C based on comparison:  
     - **HIGH (C > D):** Decrease C by 1.  
     - **EQUAL (C == D):** No change.  
     - **LOW (C < D):** Increase C by 1.  

3. **Clamp tank levels** to ≥0 if negative.  
4. **Leave the right tank unchanged** for all operations.  

**Verification**  
- Confirm the left tank (A for V1, C for V3) is adjusted by ±1 based on the comparison.  
- Ensure the right tank (B for V1, D for V3) remains unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.  

**Unresolved Cases**  
- **Valve V2 (B and C):** No observed steps in this instance.  
- **Valve V3 when C < D:** No explicit data to confirm the effect (only inferred).  
- **Valve V1 when A > B or A == B:** Untested scenarios.  

**Evidence**  
- Trajectory H17 shows consistent patterns for V3 and V1, but step 2 (V3 opening) includes an unexpected change in B, suggesting potential data inconsistencies or unaccounted factors.
