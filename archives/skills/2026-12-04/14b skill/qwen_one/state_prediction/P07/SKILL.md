

### Reusable Skill for Glyph Transition Rules

---

#### **g1 (Glyph g1)**  
**Rule:**  
When a cell with glyph **g1** is clicked, it **toggles itself** (0 → 1 or 1 → 0). This applies **regardless of the cell's value** before the click.  
**Supporting Evidence:**  
- **H01:** Clicking **I (g1)** on 1 changes it to 0.  
- **H02:** Clicking **G (g1)** on 0 changes it to 1.  
- **H03:** Clicking **I (g1)** on 1 changes it to 0.  
- **H07:** Clicking **I (g1)** on 1 changes it to 0.  
**Application Procedure:**  
- For any click on a **g1** cell, flip the value of that cell alone.  

---

#### **g2 (Glyph g2)**  
**Rule:**  
When a cell with glyph **g2** is clicked, it **toggles itself** (0 → 1 or 1 → 0). This applies **regardless of the cell's value** before the click.  
**Supporting Evidence:**  
- **H01:** Clicking **B (g3)** on 1 toggles itself and the left neighbor (A), but **H02** shows **H (g2)** on 0 toggles itself only.  
- **H02:** Clicking **A (g2)** on 1 changes it to 0. Clicking **H (g2)** on 0 changes it to 1.  
- **H08:** Clicking **G (g1)** on 1 toggles itself (confirmed for g1, not g2).  
**Application Procedure:**  
- For any click on a **g2** cell, flip the value of that cell alone.  

---

#### **g3 (Glyph g3)**  
**Rule:**  
When a cell with glyph **g3** is clicked:  
- If the cell was **1** before the click, **toggle itself and the cell to the left** (if it exists).  
- If the cell was **0** before the click, **toggle itself and the cell to the right** (if it exists).  
**Supporting Evidence:**  
- **H01:** Clicking **B (g3)** on 1 toggles itself (B) and the left neighbor (A).  
- **H07:** Clicking **B (g3)** on 1 toggles itself (B) and the left neighbor (A).  
- **H04:** Clicking **B (g3)** on 1 toggles only itself (B), but this contradicts the rule. **Uncertainty:** This inconsistency may arise from boundary conditions or unobserved rules.  
- **H09:** Clicking **B (g3)** on 1 toggles only itself (B), which contradicts the rule. **Uncertainty:** Potential exceptions exist, but the majority of evidence supports the above rule.  
**Application Procedure:**  
- For a **g3** cell:  
  - If it was **1**, toggle itself and the cell to the left (if in bounds).  
  - If it was **0**, toggle itself and the cell to the right (if in bounds).  
  - **Note:** Some observations contradict this rule, indicating possible exceptions or additional conditions.  

---

### Summary  
- **g1** and **g2** always toggle themselves.  
- **g3** toggles itself and an adjacent cell (left for 1, right for 0), but some cases contradict this.  
- **Uncertainty:** The behavior of **g3** in certain contexts (e.g., H04, H09) remains unresolved. Further data may clarify edge cases.