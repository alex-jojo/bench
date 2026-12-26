---
name: state-prediction-p05-h07
description: |
  Skill for Instance P05
---

# Skill for Instance P05

## Glyph g1 Transition Rule
**Observations:**
- Clicking **g1** on a **0** toggles the clicked cell and the cell **directly below** it (if within bounds).  
  - Example: In trajectory H07, clicking **B (g1)** (0) toggled **B** and **E**. Clicking **F (g1)** (0) toggled **F** and **I**.  
- **Unobserved Case:** Clicking **g1** on a **1** (e.g., if F were 1 and clicked) may toggle itself and the cell **above** it, but this is untested.  

**Application Procedure:**
1. Check the value of the clicked cell before the click.
2. If **0**, toggle the clicked cell and the cell **directly below** (if within bounds).
3. If **1**, the rule is **unconfirmed** (no evidence in this trajectory).

---

## Glyph g2 Transition Rule
**Observations:**
- Clicking **g2** toggles **only the clicked cell**, regardless of its initial value (0 or 1).  
  - Example: In trajectory H07, clicking **A (g2)** (1) toggled **A**. Clicking **C (g2)** (0) toggled **C**.  

**Application Procedure:**
1. Toggle the clicked cell **unconditionally** (no dependency on its value).

---

## Glyph g3 Transition Rule
**Observations:**
- Clicking **g3** on a **0** toggles the clicked cell and the cell **to the right** (if within bounds).  
  - Example: In trajectory H07, clicking **D (g3)** (0) toggled **D** and **E**.  
- Clicking **g3** on a **1** toggles **only the clicked cell**.  
  - Example: Clicking **I (g3)** (1) toggled **I** only.  

**Application Procedure:**
1. Check the value of the clicked cell before the click.
2. If **0**, toggle the clicked cell and the cell **to the right** (if within bounds).
3. If **1**, toggle the clicked cell **only**.

---

## Notes on Boundary Conditions
- Changes are **clipped at board boundaries** (e.g., clicking the rightmost cell toggles only itself for g3).
- All changes are applied **simultaneously** using the **original board state** before the click.
- **No chained clicks** are triggered by a single action.  

**Unresolved Cases:**
- The effect of clicking **g1** on a **1** is **untested** in this trajectory. Alternative rules (e.g., toggling itself and the cell above) remain possible.
