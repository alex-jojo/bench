---
name: state-prediction-p02-h10
description: |
  Provisional Skill for Instance P02
---

# Provisional Skill for Instance P02

This skill describes the observed state-transition rules for glyphs **g1**, **g2**, and **g3** based on trajectory **H10**. Rules apply to all boards and goals, but uncertainty is noted where evidence is incomplete.

---

## **Glyph g1**

**Evidence:**  
- **Step 2:** Clicked **F** (g1, value 0) → toggled to 1.  
- **Step 4:** Clicked **H** (g1, value 1) → toggled to 0.  

**Rule:**  
Clicking a **g1** cell toggles its value (0 → 1, 1 → 0).  

**Application:**  
When a **g1** button is clicked, its current value is flipped.  
[reuse skill: glyph-state-conditional-toggle | when: g1 and original value 1 | provides: toggle cell below if in bounds]

---

## **Glyph g2**

**Evidence:**  
- **Step 1:** Clicked **D** (g2, value 1) → toggled to 0.  
- **Step 3:** Clicked **D** (g2, value 0) → toggled to 1.  

**Rule:**  
Clicking a **g2** cell toggles its value (0 → 1, 1 → 0).  

**Application:**  
When a **g2** button is clicked, its current value is flipped.  
[reuse skill: glyph-state-conditional-toggle | when: g2 | provides: no neighbor effects]

---

## **Glyph g3**

**Evidence:**  
No **g3** buttons were clicked in trajectory **H10**. Initial values for **B** (g3, 0), **G** (g3, 1), and **I** (g3, 1) are observed, but no transitions are recorded.  

**Rule:**  
**Untested.** No evidence from this trajectory establishes a transition rule for **g3**.  

**Application:**  
When a **g3** button is clicked, its current value is flipped.  
[reuse skill: glyph-state-conditional-toggle | when: g3 and original value 1 | provides: toggle cell right if in bounds]  
**Note:** This behavior is untested in trajectory H10.

---

## **Unresolved Cases**  
- **g3** rules are not determined by this trajectory.  
- The problem statement mentions that clicking a 0 or 1 may affect neighboring cells differently for the same glyph, but no such effects were observed in this trajectory for **g1** or **g2**.  

**Note:** This skill is provisional and applies to the observed behavior in trajectory **H10**. Rules may vary for other boards or goals not tested here.
