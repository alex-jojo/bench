---
name: state-prediction-tk05-h06
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Comparison Logic
---

### Skill: Valve Effects Based on Tank Comparisons

**Rules Extracted from Trajectory H06:**

1. **Valve V1 (A-B):**  
   - **LOW (A < B):**  
     - A decreases by 1.  
     - C increases by 1.  
     - *Example:* Step 4: [5,7,9,1] → [4,7,10,1] (A-1, C+1).  

2. **Valve V2 (B-C):**  
   - **EQUAL (B = C):**  
     - A decreases by 1.  
     - C increases by 1.  
     - D decreases by 1.  
     - *Example:* Step 2: [5,7,7,2] → [4,7,8,1] (A-1, C+1, D-1).  
   - **LOW (B < C):**  
     - A increases by 1.  
     - C increases by 1.  
     - *Example:* Step 3: [4,7,8,1] → [5,7,9,1] (A+1, C+1).  

3. **Valve V3 (C-D):**  
   - **HIGH (C > D):**  
     - B decreases by 1.  
     - D decreases by 1.  
     - *Example:* Step 1: [5,8,7,3] → [5,7,7,2] (B-1, D-1).  

**Unresolved Cases:**  
- **V1 (A > B):** No observed examples.  
- **V2 (B > C):** No observed examples.  
- **V3 (C < D):** No observed examples.  

**Applicability:**  
Rules apply only to the observed comparisons in the trajectory. Other cases remain untested and could vary.  

**Caveats:**  
- Changes to non-connected tanks (e.g., A for V3) are inferred from observed patterns.  
- All changes are applied simultaneously, with levels clamped to zero if negative.  

**Workflow with Reused Logic:**
1. **Determine Valve and Connection:** Identify the valve (V1, V2, V3) and its connected tanks.
2. **Compare Tanks:** [reuse skill: tank-comparison-adjustment | when: comparison result | provides: level adjustments] to determine the comparison result (HIGH, EQUAL, LOW) between the connected tanks.
3. **Apply Valve-Specific Rules:** Based on the valve and comparison result, apply the defined adjustments (e.g., V1's LOW case adjusts A and C).
4. **Simultaneous Changes:** Adjust all affected tanks' levels simultaneously.
5. **Clamp to Zero:** If any tank's level drops below zero, set it to zero.

**Verification:**  
- Confirm that the comparison logic is delegated to the shared skill.  
- Ensure all adjustments follow the specified valve rules and are applied simultaneously.  
- Validate that levels are clamped to zero when necessary.  

**Constraints / Guardrails:**  
- Only the specified valve's rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.  

**Output:**  
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
