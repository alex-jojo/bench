---
name: state-prediction-p06-h04
description: |
  Skill for Instance P06
---

### Skill for Instance P06

#### **Glyph g1 Rules**
- **When clicked on 0**: Flip **self**, **right**, and **down** neighbors.
  - **Evidence**: In step 3 of trajectory H04, clicking E (g1) on 0 flipped E (self), F (right), and H (down). Neighbor values: (0,0) → 1 (F), (0,1) → 0 (H).
- **When clicked on 1**: Unobserved. No evidence in the trajectory.

#### **Glyph g2 Rules**
- **When clicked on 0**: Flip **self**, **left**, and **up** neighbors (clipped at boundaries).
  - **Evidence**: 
    - Step 2: Clicking C (g2) on 0 flipped C (self) and B (left). No up neighbor (boundary).
    - Step 5: Clicking H (g2) on 0 flipped H (self), G (left), and E (up).
- **When clicked on 1**: Unobserved. No evidence in the trajectory.

#### **Glyph g3 Rules**
- **When clicked on 0 or 1**: Flip **self** only. No neighbors affected.
  - **Evidence**: 
    - Step 1: Clicking B (g3) on 1 flipped B (self).
    - Step 4: Clicking D (g3) on 0 flipped D (self).

---

### **Application Procedure**
1. **Identify the clicked cell's glyph and its original value (0 or 1)**.
2. **Apply the rule for the glyph and original value**:
   - **g1 (0)**: Flip self, right, and down neighbors. Use neighbor_table for (clicked=0, neighbor=0/1) to determine new values.
   - **g2 (0)**: Flip self, left, and up neighbors. Use neighbor_table for (clicked=0, neighbor=0/1) to determine new values.
   - **g3 (any)**: Flip self only.
3. **Clip changes at board boundaries** (e.g., no up neighbor for row 1, no left neighbor for column 1).
4. **Update all cells simultaneously** using the original board state.

---

### **Unresolved Cases**
- **g1 when clicked on 1** and **g2 when clicked on 1** are untested. No evidence in the trajectory to infer their behavior. These cases remain uncertain.
