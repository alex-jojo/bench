---
name: state-prediction-p03-h20
description: |
  Skill for Instance P03
---

### Skill for Instance P03

This skill defines the state transition rules for glyphs **g1**, **g2**, and **g3** based on observations from trajectory **H20**. Each rule specifies how clicking a button affects the board, including the clicked cell and its neighbors.

---

#### **g1: Flip self and right/down neighbors if original value is 1**

**Supporting Evidence:**
- **Step 1 (click B):** Original value of B (g1) was **1**. After clicking:
  - B flipped from **1 → 0**.
  - Right neighbor (C) flipped from **1 → 0**.
  - Down neighbor (E) flipped from **0 → 1**.
- **Step 2 (click H):** Original value of H (g1) was **1**. After clicking:
  - H flipped from **1 → 0**.
  - Right neighbor (I) flipped from **0 → 1**.
- **Step 5 (click B):** Original value of B (g1) was **0**. After clicking:
  - B flipped from **0 → 1**.
  - No neighbor changes, consistent with **no effect when original value is 0**.

**Application Procedure:**
1. When clicking a **g1** button:
   - Flip the clicked cell.
   - If the original value of the clicked cell was **1**, also flip its **right** and **down** neighbors.
   - Ignore out-of-bound neighbors (e.g., bottom row has no down neighbor).

---

#### **g3: Flip self only**

**Supporting Evidence:**
- **Step 3 (click G):** Original value of G (g3) was **1**. After clicking:
  - G flipped from **1 → 0**.
  - No neighbor changes.
- **Step 4 (click D):** Original value of D (g3) was **0**. After clicking:
  - D flipped from **0 → 1**.
  - No neighbor changes.
- **Step 6 (click G):** Original value of G (g3) was **0**. After clicking:
  - G flipped from **0 → 1**.
  - No neighbor changes.

**Application Procedure:**
1. When clicking a **g3** button:
   - Flip the clicked cell.
   - No effect on neighbors, regardless of original value.

---

#### **g2: Flip self only (limited evidence)**

**Supporting Evidence:**
- **Step 8 (click A):** Original value of A (g2) was **0**. After clicking:
  - A flipped from **0 → 1**.
  - No neighbor changes.

**Application Procedure:**
1. When clicking a **g2** button:
   - Flip the clicked cell.
   - No effect on neighbors (based on limited evidence; further data may refine this rule).

---

### **Uncertainty Notes:**
- **g2** has insufficient data (only one click observed). The rule assumes no neighbor effects, but this may not hold for all cases.
- Rules for **g1** and **g3** are fully supported by multiple observations.
