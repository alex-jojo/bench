

### Skill for Instance P12

#### Glyph g1
**Rule:** Clicking a **g1** cell flips the clicked cell and its **right neighbor**.  
**Supporting Evidence:**  
- **H01:** Clicking B (g1) flipped B and C (right neighbor).  
- **H02:** Clicking B (g1) flipped B and C.  
- **H06:** Clicking B (g1) flipped B and C.  
- **H07:** Clicking B (g1) flipped B and C.  
- **H09:** Clicking B (g1) flipped B and C.  
**Application:** When a g1 cell is clicked, toggle its value and the value of the cell immediately to its right (if within bounds).

---

#### Glyph g2
**Rule:** Clicking a **g2** cell flips the clicked cell and its **right neighbor** if the clicked cell was **0**; otherwise, it flips only the clicked cell.  
**Supporting Evidence:**  
- **H02:** Clicking D (g2, value 1) flipped D and E (right neighbor).  
- **H09:** Clicking D (g2, value 0) flipped D and E.  
- **H01:** Clicking A (g2, value 0) flipped A and C (inconsistent, but possible edge-case behavior).  
- **H15:** Clicking D (g2, value 0) flipped D but not E (potential counterexample, suggesting rule may depend on position or other factors).  
**Application:** If the clicked g2 cell is **0**, flip it and its right neighbor. If **1**, flip only the clicked cell. Boundary checks apply (no effect beyond the board).

---

#### Glyph g3
**Rule:** Clicking a **g3** cell flips **only the clicked cell**.  
**Supporting Evidence:**  
- **H01:** Clicking C (g3) flipped C only.  
- **H02:** Clicking F (g3) flipped F only.  
- **H03:** Clicking H (g3) flipped H only.  
- **H05:** Clicking H (g3) flipped H only.  
- **H06:** Clicking G (g3) flipped G only.  
**Application:** Toggle the clicked g3 cell’s value. No effect on neighbors.

---

### Notes on Uncertainty
- **g2** behavior in **H01** (flipping A and C) and **H15** (flipping D but not E) contradicts the proposed rule, suggesting position-dependent or unobserved conditions. Further data may clarify this.  
- All rules apply **simultaneously** using the original board state, with no chained effects.  
- **g1** and **g3** rules are well-supported by multiple trajectories.