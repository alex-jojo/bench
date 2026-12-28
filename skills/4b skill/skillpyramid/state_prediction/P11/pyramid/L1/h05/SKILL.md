---
name: state-prediction-p11-h05
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1 Rules**
- **When clicked on 0**: [reuse skill: base-cell-flip | when: clicking g1 cell | provides: flip clicked cell] and then apply neighbor-based rules (right and below) as per trajectory examples.  
  - Example: Clicking **F (g1, 0)** flips **F** and **I** (below).  
  - Example: Clicking **G (g1, 0)** flips **G** and **H** (right).  
  - Example: Clicking **A (g1, 0)** flips **A** and **B** (right), **D** (below), but in the trajectory, only **A** flipped (possibly due to boundary constraints or incomplete data).  

- **When clicked on 1**: No explicit rule in the trajectory, but inferred from the need to avoid contradictions.  

#### **Glyph g2 Rules**
- **When clicked on 0 or 1**: [reuse skill: base-cell-flip | when: clicking g2 cell | provides: flip clicked cell]  
  - Example: Clicking **E (g2, 1)** flips **E** to 0.  
  - Example: Clicking **E (g2, 0)** flips **E** to 1.  

#### **Glyph g3 Rules**
- **When clicked on 1**: [reuse skill: base-cell-flip | when: clicking g3 cell | provides: flip clicked cell]  
  - Example: Clicking **H (g3, 1)** flips **H** to 0.  
- **When clicked on 0**: No explicit rule in the trajectory, but inferred from the need to avoid contradictions.  

---

### **Supporting Evidence and Application Procedure**

#### **Glyph g1**
- **Evidence**:  
  - Clicking **F (g1, 0)** caused **F** and **I** to flip.  
  - Clicking **G (g1, 0)** caused **G** to flip.  
  - Clicking **A (g1, 0)** caused **A** to flip.  
- **Application**:  
  - When clicking a **g1** cell with **0**, first apply [reuse skill: base-cell-flip | when: clicking g1 cell | provides: flip clicked cell], then apply neighbor-based rules (right and below) as per trajectory examples.  

#### **Glyph g2**
- **Evidence**:  
  - Clicking **E (g2, 1)** flipped **E** to 0.  
  - Clicking **E (g2, 0)** flipped **E** to 1.  
- **Application**:  
  - [reuse skill: base-cell-flip | when: clicking g2 cell | provides: flip clicked cell]  

#### **Glyph g3**
- **Evidence**:  
  - Clicking **H (g3, 1)** flipped **H** to 0.  
- **Application**:  
  - [reuse skill: base-cell-flip | when: clicking g3 cell | provides: flip clicked cell]  

---

### **Unresolved Cases**
- **g1 when clicked on 1**: No trajectory data to confirm the rule.  
- **g3 when clicked on 0**: No trajectory data to confirm the rule.  

This skill is based on the observed transitions and the need to avoid contradictions, but further data would be required to fully define all rules.
