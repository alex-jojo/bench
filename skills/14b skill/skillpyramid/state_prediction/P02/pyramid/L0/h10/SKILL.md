---
name: state-prediction-p02-h10
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Evidence from Trajectory H10**:  
- Clicked **F (g1)** when its value was **0** (before: "101010111", after: "101011111").  
- Clicked **H (g1)** when its value was **1** (before: "101111111", after: "101111101").  
**Observation**: In both cases, **only the clicked cell flipped** (0→1 or 1→0). No neighbors changed.  

**Rule**:  
When a **g1** cell is clicked, **flip the clicked cell's value** (0→1 or 1→0). **No neighbors are affected**.  

---

#### **Glyph g2**  
**Evidence from Trajectory H10**:  
- Clicked **D (g2)** when its value was **1** (before: "101110111", after: "101010111").  
- Clicked **D (g2)** again when its value was **0** (before: "101011111", after: "101111111").  
**Observation**: In both cases, **only the clicked cell flipped** (1→0 or 0→1). No neighbors changed.  

**Rule**:  
When a **g2** cell is clicked, **flip the clicked cell's value** (0→1 or 1→0). **No neighbors are affected**.  

---

#### **Glyph g3**  
**Evidence from Trajectory H10**:  
- Buttons **B (g3)**, **G (g3)**, and **I (g3)** were **not clicked** in this trajectory.  
**Observation**: **No data** available to infer rules for **g3**.  

**Uncertainty**:  
The rules for **g3** cannot be determined from this trajectory. Additional observations (e.g., clicking g3 cells) are required to establish their behavior.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Flip the clicked cell's value** (0→1 or 1→0) for **g1** or **g2**.  
4. **Ignore neighbors** for **g1** and **g2**.  
5. **For g3**, no rule is known from this data; further testing is required.  

**Caveat**: This skill applies to **g1** and **g2** based on the observed behavior in trajectory H10. **g3** remains unresolved.
