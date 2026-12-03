---
name: state-prediction-tk12-h18
description: |
  Skill: Valve Action Rules Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Action Rules Based on Tank Comparisons

**Applicability:**  
This skill applies to the specific valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) defined in the task. It reuses the atomic adjustment logic from `adjust-left-tank-by-comparison` for consistent behavior across all valves.

---

### **Workflow**  
1. **Determine the comparison** between the left and right tanks of the connected pair (e.g., A-B for V1).  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
2. **Trigger the adjustment logic** for the specified valve and comparison result:  
   ```text
   [reuse skill: adjust-left-tank-by-comparison | when: valve action triggered | provides: atomic left-tank adjustment]
   ```
   - The `adjust-left-tank-by-comparison` skill will handle the specific adjustment based on the valve (V1/V2/V3) and comparison (HIGH/EQUAL/LOW).  
3. **Clamp tank levels** to ≥0 if negative.  

---

### **Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

---

### **Verification**  
- Confirm the left tank of the connected pair is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

---

### **Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

```text
[reuse skill: adjust-left-tank-by-comparison | when: valve action triggered | provides: atomic left-tank adjustment]
