---
name: state-prediction-tk10-h15
description: |
  Skill: Valve Effect Rules Based on Tank Comparisons using shared adjustment logic
---

### Skill: Valve Effect Rules Based on Tank Comparisons

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):**  
     - A increases by 1.  
     - B remains unchanged.  
     - C decreases by 1.  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 1 (A=4, B=2 → A=5, B=2, C=3, D=4).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):**  
     - A increases by 1.  
     - B decreases by 1.  
     - C remains unchanged.  
     - D decreases by 1.  
     *Example:* Trajectory H15, Step 4 (B=2, C=1 → A=8, B=1, C=1, D=5).  
   - **EQUAL (B = C):**  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 7 (B=0, C=0 → D=5 → 6).

3. **Valve V3 (C and D):**
   - **LOW (C < D):**  
     - D decreases by 1.  
     *Example:* Trajectory H15, Step 8 (C=0, D=6 → D=5).  
   - **EQUAL (C = D):**  
     - D increases by 1.  
     *Example:* Trajectory H15, Step 7 (C=0, D=5 → D=6).

**Unresolved Cases:**
- **V1 (A and B):**
  - **EQUAL (A = B):** No observed examples.  
  - **LOW (A < B):** No observed examples.  
- **V2 (B and C):**
  - **LOW (B < C):** No observed examples.  
- **V3 (C and D):**
  - **HIGH (C > D):** No observed examples.  

**Applicability:**  
The rules apply when the specified valve is opened, and the comparison between its assigned tanks matches the condition (HIGH, EQUAL, LOW). Unresolved cases cannot be inferred from the given trajectory and may require additional evidence.  

**Citations:**  
- Trajectory H15 steps 1–8 provide evidence for the supported rules.  
- No evidence exists for unresolved cases.

### Workflow Adjustments
[reuse skill: tank-comparison-adjustment | when: valve is opened | provides: tank level adjustments based on comparisons]

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.
