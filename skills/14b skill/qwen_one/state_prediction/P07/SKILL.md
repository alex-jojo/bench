

### Reusable Skill for Glyph Transition Rules

#### **g1 Rule**
- **Effect**: Clicking a **g1** button **flips its own value** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - In **H01**, clicking **I (g1)** (value 1) flips it to 0.  
  - In **H02**, clicking **G (g1)** (value 0) flips it to 1.  
  - In **H03**, clicking **I (g1)** (value 1) flips it to 0.  
  - In **H07**, clicking **C (g1)** (value 1) flips it to 0, and later clicking **C (g1)** (value 0) flips it to 1.  
- **Application**: Regardless of the clicked cell's original value (0 or 1), **only the clicked cell** is flipped. No neighbors are affected.

---

#### **g2 Rule**
- **Effect**: Clicking a **g2** button **flips its own value** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - In **H01**, clicking **B (g2)** (value 1) flips it to 0.  
  - In **H02**, clicking **A (g2)** (value 1) flips it to 0, and later clicking **H (g2)** (value 0) flips it to 1.  
  - In **H04**, clicking **B (g2)** (value 1) flips it to 0, and later clicking **F (g2)** (value 1) flips it to 0.  
- **Application**: Similar to **g1**, **only the clicked cell** is flipped. No neighbor changes are observed.

---

#### **g3 Rule**
- **Effect**: Clicking a **g3** button **flips its own value** (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - In **H01**, clicking **B (g3)** (value 1) flips it to 0.  
  - In **H02**, clicking **D (g3)** (value 0) flips it to 1.  
  - In **H04**, clicking **E (g3)** (value 1) flips it to 0, and later clicking **D (g3)** (value 0) flips it to 1.  
- **Application**: Like **g1** and **g2**, **only the clicked cell** is flipped. No neighbor interactions are observed in the provided trajectories.

---

### **Conclusion**
All glyphs (**g1**, **g2**, **g3**) share the **same transition rule**: **clicking a button flips its own value (0 ↔ 1)**, with **no effect on neighbors**. This rule is consistent across all trajectories, regardless of the glyph or the clicked cell's original value. The problem's emphasis on glyph-specific rules may be a red herring in this instance, as the provided data does not show any differences in behavior between glyphs.