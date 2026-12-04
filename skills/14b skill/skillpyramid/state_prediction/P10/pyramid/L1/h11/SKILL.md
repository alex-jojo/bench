---
name: state-prediction-p10-h11
description: |
  Glyph Transition Rules (Instance P10) with Toggle Delegation
---

### Glyph Transition Rules (Instance P10)

#### **g1**
**Evidence:**  
- Clicking **D** (g1) in step 2:  
  - Before: D=1 → After: D=0 (toggled).  
- Clicking **D** (g1) in step 6:  
  - Before: D=0 → After: D=1 (toggled).  
- Clicking **H** (g1) is not observed in the trajectory, but the pattern holds for g1.  

**Rule:**  
Clicking a **g1** cell triggers the core toggle operation via the shared capability.  

**Application:**  
[reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self-value]  
No neighboring cells are affected.  

---

#### **g2**  
**Evidence:**  
- Clicking **E** (g2) in step 1:  
  - Before: E=0 → After: E=1 (toggled).  
- Clicking **G** (g2) in step 3:  
  - Before: G=0 → After: G=1 (toggled).  
- Clicking **G** (g2) in step 5:  
  - Before: G=1 → After: G=0 (toggled).  

**Rule:**  
Clicking a **g2** cell triggers the core toggle operation via the shared capability.  

**Application:**  
[reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self-value]  
No neighboring cells are affected.  

---

#### **g3**  
**Evidence:**  
- Clicking **A** (g3) in step 4:  
  - Before: A=1 → After: A=0 (toggled).  

**Rule:**  
Clicking a **g3** cell triggers the core toggle operation via the shared capability.  

**Application:**  
[reuse skill: toggle-cell-value | when: cell clicked | provides: toggle self-value]  
No neighboring cells are affected.  

---

### **Unresolved Cases**  
- **Neighboring Cell Effects:** The trajectory only shows toggling of the clicked cell. The problem statement notes that same-glyph rules might affect neighboring cells differently depending on the clicked cell's state (0 or 1). However, no such effects are observed in the provided data, and the shared `toggle-cell-value` skill explicitly does not affect neighbors.  
- **Glyph-Specific Rules:** While the trajectory supports a uniform toggle rule for all glyphs, the problem implies that glyphs may have distinct rules. This remains untested due to limited observations.  

### **Conclusion**  
The observed behavior suggests that **all glyphs (g1, g2, g3)** trigger the shared toggle operation upon being clicked. This base functionality is delegated to the `toggle-cell-value` skill, while glyph-specific or neighbor-affected rules remain untested in the provided trajectory.
