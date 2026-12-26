

# Synthesized Skill for Instance P07

## **Glyph-Specific Transition Rules**

### **Glyph g1 (Cells C, G, I)**  
**Rule:**  
Clicking a **g1** cell toggles its value (0 ↔ 1) **regardless of its state**. No neighboring cells are affected.  

**Evidence:**  
- Observed in multiple trajectories (H01, H02, H03, H05, H11, H17, H18) where clicking toggled the cell (0→1 or 1→0) without neighbor changes.  
- **Unresolved Case:** No evidence for clicking a **g1** cell with value **1** (H07, H12). Assume rule applies symmetrically unless contradicted.  

**Application:**  
- Toggle the clicked cell’s value.  
- Apply changes simultaneously using the original board state.  

---

### **Glyph g2 (Cells A, F, H)**  
**Rule:**  
**Two competing interpretations exist:**  
1. **Simple Toggle (Majority View):** Clicking a **g2** cell toggles its value (0 ↔ 1) **regardless of its state** (H02, H03, H04, H05, H06, H09, H10, H11, H13, H15, H17, H18).  
2. **State-Dependent Toggle (H08, H16, H19):**  
   - If the cell is **0**, toggle itself and the **right neighbor** (if within bounds).  
   - If the cell is **1**, toggle only itself.  

**Evidence:**  
- H08 and H16 show clicking **g2** (value 1) toggling itself and right neighbor (e.g., H→I).  
- H19 confirms this rule for **g2** when value is **0** (e.g., F→E).  
- Other sources (e.g., H02, H03) report only self-toggle.  

**Application:**  
- **If using H08/H16/H19 rules:**  
  - Check the cell’s value before the click.  
  - If **0**, toggle itself and right neighbor (clip at boundaries).  
  - If **1**, toggle only itself.  
- **If using majority view:** Toggle only the clicked cell.  

**Unresolved Case:** Conflicting interpretations; apply the **state-dependent rule** if neighbor toggles were observed in the trajectory.  

---

### **Glyph g3 (Cells B, D, E)**  
**Rule:**  
Clicking a **g3** cell toggles itself and its **left neighbor** (if within bounds) **only if the cell is 1**. If the cell is **0**, toggle only itself.  

**Evidence:**  
- Observed in H01 (B:1→0 + A:0→1), H10 (E:0→1 + D:0→1), H11 (E:0→1 + D:0→1), H15 (B:1→0 + A:0→1), H16 (D:1→0 + C:0→1).  
- **Unresolved Case:** H12 claims clicking **g3** (value 0) toggles only itself, conflicting with others.  

**Application:**  
- Check the cell’s value before the click.  
  - If **1**, toggle itself and left neighbor (clip at boundaries).  
  - If **0**, toggle only itself.  

**Unresolved Case:** H12’s conflicting rule (clicking **g3** with 0 toggles left neighbor) is unconfirmed. Assume the majority rule applies unless trajectory data contradicts it.  

---

## **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click using the original board state.  
3. **Apply the corresponding rule:**  
   - **g1:** Toggle the clicked cell (0↔1).  
   - **g2:**  
     - If using **simple toggle** (majority rule): Toggle only the clicked cell.  
     - If using **state-dependent rule** (H08/H16/H19):  
       - If value is **0**, toggle itself and right neighbor (if within bounds).  
       - If value is **1**, toggle only itself.  
   - **g3:**  
     - If value is **1**, toggle itself and left neighbor (if within bounds).  
     - If value is **0**, toggle only itself.  
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
5. **Apply all changes simultaneously** using the original board state.  

---

## **Unresolved Cases**  
- **g2:** Conflicting rules between **simple toggle** and **state-dependent toggle**. Use the **state-dependent rule** if neighbor toggles were observed in the trajectory.  
- **g3:** H12 claims clicking **g3** (value 0) toggles only itself, conflicting with other sources. Assume the majority rule (toggle only itself for 0) unless trajectory data contradicts it.  
- **g1:** No evidence for clicking **g1** (value 1) in some sources (H07, H12). Assume the toggle rule applies symmetrically.  

---

## **Summary**  
- **g1 and g3** have consistent rules based on the majority of sources.  
- **g2** has **two competing interpretations**; resolve based on trajectory evidence (e.g., presence of neighbor toggles).  
- All changes are applied **simultaneously** using the original board state.  
- **Boundary clipping** applies (e.g., no left neighbor for column 1).  

This skill assumes the **state-dependent rules** for **g2** and **g3** if trajectory data supports neighbor toggles. Use the **simple toggle** for **g2** if no neighbor changes were observed.