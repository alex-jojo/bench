---
name: state-prediction-p08-h20
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Evidence:**  
- Clicking **I** (g1) in state `001101001` (value 1) flipped it to 0.  
- Clicking **I** again (g1) in state `001101010` (value 0) flipped it to 1.  
- Clicking **E** (g1) in state `101101111` (value 0) flipped it to 1.  
- Clicking **E** again (g1) in state `101111111` (value 1) flipped it to 0.  

**Rule:**  
Clicking a **g1** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g1** button is clicked, toggle its value.  

---

## Glyph g2
**Evidence:**  
- Clicking **G** (g2) in state `001101011` (value 0) flipped it to 1.  
- Clicking **C** (g2) in state `101111111` (value 1) flipped it to 0.  

**Rule:**  
Clicking a **g2** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g2** button is clicked, toggle its value.  

---

## Glyph g3
**Evidence:**  
- Clicking **H** (g3) in state `001101000` (value 0) flipped it to 1.  
- Clicking **A** (g3) in state `001101111` (value 0) flipped it to 1.  

**Rule:**  
Clicking a **g3** button flips its value (0→1 or 1→0). No neighboring cells are affected.  

**Application:**  
When a **g3** button is clicked, toggle its value.  

---

## Summary  
All three glyphs (**g1**, **g2**, **g3**) follow the same rule: clicking a button toggles its value. No neighbor interactions were observed in the provided trajectory. This skill applies universally to all glyphs in this instance.  

**Unresolved Cases:**  
- The problem statement mentions that neighbor interactions may depend on the clicked cell's value (0 vs. 1), but no such cases were observed in this trajectory. Further data would be needed to confirm or refute this possibility.
