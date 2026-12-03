---
name: state-prediction-tk10-h03
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Tank Comparisons

#### **Rules Extracted from Trajectory H03**
1. **Valve V1 (A ↔ B):**  
   - **LOW (A < B):** Decrease **B** by 1.  
   - **EQUAL (A = B):** Increase **B** by 1.  
   - **HIGH (A > B):** Untested.  

2. **Valve V3 (C ↔ D):**  
   - **LOW (C < D):** Decrease **D** by 1.  
   - **EQUAL (C = D):** Untested.  
   - **HIGH (C > D):** Untested.  

3. **Valve V2 (B ↔ C):**  
   - **LOW (B < C):** Increase **D** by 1.  
   - **EQUAL (B = C):** Untested.  
   - **HIGH (B > C):** Untested.  

---

#### **Key Observations**
- **V1's behavior** is fully supported by the trajectory.  
- **V3's behavior** is partially supported.  
- **V2's behavior** is ambiguous, with only the **LOW** case observed.  

#### **Unresolved Cases**
- **V1's HIGH**, **V2's HIGH/EQUAL**, and **V3's EQUAL/HIGH** comparisons are untested.  

#### **Applicability**
- Use the observed rules for **V1** and **V3** when their respective comparisons are **LOW**.  
- For **V2**, apply the **LOW** rule (increase **D**) if **B < C**. Other cases require further experimentation.  

#### **Evidence Cited**
- **Trajectory H03** steps 1, 2, 3, 4, 5, 6, 7 provide direct evidence for V1, V3, and V2's LOW cases.  

---

#### **Workflow (Revised with Shared Logic)**
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is being opened.  
2. **Reuse Adjustment Logic**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve is opened | provides: tank level adjustments]
   ```  
   - The shared skill handles comparison determination, adjustment application, and simultaneous changes.  
3. **Apply Specific Rules**:  
   - **V1 (A-B):** Use observed **LOW** (decrease B) and **EQUAL** (increase B) rules.  
   - **V3 (C-D):** Use observed **LOW** (decrease D) rule.  
   - **V2 (B-C):** Use observed **LOW** (increase D) rule.  
4. **Clamp Levels**: Ensure no tank level drops below zero.  

---

#### **Verification**
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

#### **Constraints / Guardrails**
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

#### **Output**
- Updated levels of all four tanks after applying the valve's adjustment.
