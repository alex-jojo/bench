---
name: state-prediction-p01-h17
description: |
  Skill for Instance P01
---

# Skill for Instance P01

## Glyph g1 Rules
**Observations:**
- Clicking g1 (A, H, I) on **0** flips the clicked cell and its **up neighbor** (if exists).  
  - Example: Clicking I (g1) on 0 flipped I (0→1) and its up neighbor E (1→0).  
  - Example: Clicking A (g1) on 0 flipped A (0→1) (no up neighbor, so only A changed).  
- Clicking g1 on **1** flips the clicked cell only.  
  - Example: Clicking A (g1) on 1 flipped A (1→0).  

**Application:**  
When clicking a g1 cell:  
- If the cell is **0**, flip it and its **up neighbor** (if within bounds).  
- If the cell is **1**, flip it only.  

---

## Glyph g2 Rules
**Observations:**
- Clicking g2 (E, F, G) on **0** has **no effect**.  
  - Example: Clicking G (g2) on 0 left the board unchanged.  
- Clicking g2 on **1** flips the clicked cell and its **right neighbor** (if exists).  
  - Example: Clicking E (g2) on 1 flipped E (1→0) and its right neighbor F (0→1).  

**Application:**  
When clicking a g2 cell:  
- If the cell is **0**, do nothing.  
- If the cell is **1**, flip it and its **right neighbor** (if within bounds).  

---

## Glyph g3 Rules
**Observations:**
- Clicking g3 (B, C, D) on **0** flips the clicked cell.  
  - Example: Clicking C (g3) on 0 flipped C (0→1).  
  - Example: Clicking B (g3) on 0 flipped B (0→1).  
- Clicking g3 on **1** has **no effect**.  
  - Example: Clicking B (g3) on 1 left the board unchanged.  

**Application:**  
When clicking a g3 cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, do nothing.  

---

## Unresolved Cases
- **g1's "up neighbor" rule** applies only to the observed positions (e.g., I→E, A→none). No data confirms other neighbor directions (e.g., left, right, down).  
- **g2's "right neighbor" rule** applies to E→F. No data confirms if other positions (e.g., G→none) behave similarly.  
- **g3's behavior** is fully confirmed for 0 and 1.  

**Note:** Rules apply to any board with the same glyph layout. Boundary clipping is enforced (e.g., no up neighbor for top row, no right neighbor for rightmost column).
