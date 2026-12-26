---
name: state-prediction-tk12-h01
description: |
  Skill: Valve Behavior Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Behavior Based on Tank Comparisons with Reused Adjustment Logic

**Purpose**  
Predicts tank levels after opening a specified valve by reusing a shared comparison-based adjustment mechanism for connected tank pairs.

**When to Use**  
- When a valve (V1, V2, or V3) is opened exactly once.  
- When the adjustment depends on the comparison between connected tanks (A-B, B-C, C-D).  

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  

**Workflow**  
1. **For Valve V1 (A and B):**  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: V1 opened | provides: comparison-based adjustment for A-B]
   ```  
   - Compares A and B, adjusts A based on HIGH/EQUAL/LOW.  
   - Leaves B unchanged.  

2. **For Valve V2 (B and C):**  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: V2 opened | provides: comparison-based adjustment for B-C]
   ```  
   - Compares B and C, adjusts B based on HIGH/EQUAL/LOW.  
   - Leaves C unchanged.  

3. **For Valve V3 (C and D):**  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: V3 opened | provides: comparison-based adjustment for C-D]
   ```  
   - Compares C and D, adjusts C based on HIGH/EQUAL/LOW.  
   - Leaves D unchanged.  

**Verification**  
- Confirm the left tank of the connected pair is adjusted by ±1 based on comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
