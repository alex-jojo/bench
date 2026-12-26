---
name: state-prediction-p04-h15
description: |
  Skill for Instance P04
---

### Skill for Instance P04

#### Glyph g1
**Evidence**:  
- Clicking G (g1, value 1) in **Step 1** flipped itself (from 1 to 0).  
- Clicking D (g1, value 1) in **Step 4** flipped itself (from 1 to 0).  
- Clicking G (g1, value 1) in **Step 6** had **no effect** (remained 1).  

**Inference**:  
When **g1** is clicked and its original value is **1**, it **flips itself** in most cases. However, **Step 6** contradicts this, suggesting the rule may depend on unobserved conditions (e.g., neighbor values or boundary checks). **Uncertainty remains** due to inconsistent outcomes.

**Application**:  
- Click a **g1** cell with value **1** to flip it.  
- If no change occurs, recheck the original value and neighbors for potential dependencies.

---

#### Glyph g2
**Evidence**:  
- Clicking F (g2, value 1) in **Step 3** flipped itself (from 1 to 0).  
- Clicking H (g2, value 0) in **Step 7** flipped its **right neighbor** (I) from 1 to 0.  

**Inference**:  
- If **g2** is clicked and its original value is **1**, it **flips itself**.  
- If its original value is **0**, it **flips the right neighbor** (if it exists).  

**Application**:  
- Click a **g2** cell with value **1** to flip it.  
- Click a **g2** cell with value **0** to flip its **right neighbor** (if in bounds).

---

#### Glyph g3
**Evidence**:  
- Clicking C (g3, value 1) in **Step 5** flipped itself (from 1 to 0) and its **left neighbor** (B) from 0 to 1.  

**Inference**:  
- If **g3** is clicked and its original value is **1**, it **flips itself and its left neighbor** (if it exists).  

**Application**:  
- Click a **g3** cell with value **1** to flip it and its **left neighbor** (if valid).  

---

### Summary
- **g1**: Flips itself on 1, but **inconsistent behavior** observed (e.g., Step 6).  
- **g2**: Flips self on 1, or right neighbor on 0.  
- **g3**: Flips self and left neighbor on 1.  

**Unresolved Cases**:  
- **g1** requires further data to resolve the discrepancy in Step 6.  
- Rules apply **independently of board boundaries** (neighbors are clipped if out of bounds).  

**Trajectory Reference**:  
- **H15** (Steps 1–8) provides all observed transitions.
