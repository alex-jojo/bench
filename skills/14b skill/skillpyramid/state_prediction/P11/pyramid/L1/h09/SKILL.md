---
name: state-prediction-p11-h09
description: |
  Skill for Instance P11 with reused self-toggle capability
---

# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a g1 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **B** (g1) in state `011101000` (B=1) changed it to `001101000` (B=0).  
- Clicking **G** (g1) in state `001101000` (G=0) changed it to `001101100` (G=1).  
**Application:** When a g1 cell is clicked, [reuse skill: cell-toggle-self | when: any click | provides: toggle self].  

---

## Glyph g2
**Rule:** When a g2 button is clicked and its original value is **0**, it flips the clicked cell and its **left neighbor**. If the original value is **1**, the effect is not observed in this trajectory.  
**Evidence:**  
- Clicking **E** (g2) in state `001101100` (E=0) changed it to `001111100` (E=1) and flipped **G** (left neighbor) from 0→1.  
**Application:** When a g2 cell is clicked, [reuse skill: cell-toggle-self | when: any click | provides: toggle self]. If the original value of the clicked cell was 0, flip its left neighbor.  

---

## Glyph g3
**Rule:** Clicking a g3 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **I** (g3) in state `011101001` (I=1) changed it to `011101000` (I=0).  
- Clicking **H** (g3) in state `001111100` (H=0) changed it to `001111110` (H=1).  
**Application:** When a g3 cell is clicked, [reuse skill: cell-toggle-self | when: any click | provides: toggle self].  

---

## Unresolved Cases
- **g2** when clicked on a **1**: No observation in this trajectory. The rule may differ, but evidence is insufficient to determine.  
- All other glyphs (g1, g3) show consistent self-flip behavior with no neighbor effects.  

**Cited Trajectory:** H09 (steps 2–5).
