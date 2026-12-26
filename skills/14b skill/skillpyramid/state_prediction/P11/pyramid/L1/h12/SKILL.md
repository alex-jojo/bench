---
name: state-prediction-p11-h12
description: |
  Skill for Instance P11 with reused self-toggle capability
---

# Skill for Instance P11  

## Glyph g1  
**Rule:** Clicking a `g1` button toggles the clicked cell's value (0↔1) via [reuse skill: cell-toggle-self | when: glyph clicked | provides: self-toggle]. No neighbors are affected.  
**Evidence:**  
- **Step 1:** Clicking `B` (g1, 0) flipped B from 0 to 1.  
- **Step 3:** Clicking `B` (g1, 1) flipped B from 1 to 0.  
- **Step 5:** Clicking `F` (g1, 1) flipped F from 1 to 0.  
**Application:** When a `g1` button is clicked, the self-toggle operation is delegated to `cell-toggle-self`, which inverts the clicked cell's value. No neighbors are affected.  

---

## Glyph g2  
**Rule:** When a `g2` button is clicked **and its original value is 1**, it toggles the clicked cell's value via [reuse skill: cell-toggle-self | when: glyph clicked | provides: self-toggle] and flips its right neighbor. The effect when clicked on a 0 is **untested**.  
**Evidence:**  
- **Step 2:** Clicking `D` (g2, 1) flipped D (from 1→0) and E (from 1→0).  
**Application:** If a `g2` button is 1, clicking it triggers `cell-toggle-self` to invert the clicked cell, then separately flips the right neighbor. If it is 0, the effect is unknown (no observations).  

---

## Glyph g3  
**Rule:** Clicking a `g3` button toggles the clicked cell's value via [reuse skill: cell-toggle-self | when: glyph clicked | provides: self-toggle] and flips its right neighbor, regardless of the clicked cell’s original value (0 or 1).  
**Evidence:**  
- **Step 4:** Clicking `H` (g3, 0) flipped H (0→1) and I (1→0).  
- **Step 6:** Clicking `H` (g3, 1) flipped H (1→0) and I (0→1).  
**Application:** When a `g3` button is clicked, `cell-toggle-self` inverts the clicked cell, and the right neighbor is flipped separately.  

---

### Unresolved Cases  
- **g2 on 0:** No observations exist for a `g2` button clicked when its value is 0. The rule for this case remains unknown.  
- **Boundary clipping:** The rules do not specify behavior for right neighbors at the board’s edge (e.g., column 3). For example, clicking `I` (column 3) would have no right neighbor, but this case is untested.  

### Usage  
To apply these rules:  
1. Identify the glyph of the clicked button.  
2. Check its original value (0 or 1).  
3. Apply the corresponding effect:  
   - **g1:** Use `cell-toggle-self` to flip the clicked cell.  
   - **g2 (if original value is 1):** Use `cell-toggle-self` to flip the clicked cell, then flip the right neighbor.  
   - **g3:** Use `cell-toggle-self` to flip the clicked cell, then flip the right neighbor.  
4. Ensure updates are applied simultaneously using the original board state.
