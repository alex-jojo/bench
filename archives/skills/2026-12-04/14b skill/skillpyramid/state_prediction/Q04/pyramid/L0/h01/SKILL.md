---
name: state-prediction-q04-h01
description: |
  Provisional Skill for Instance Q04
---

### Provisional Skill for Instance Q04

**Supported Rules:**
- **K3 (B - Blue):**  
  When both blue cards are in the **left half** (positions 1–3), pressing **K3** moves the **rightmost blue card** to the **front** (position 1), and the other blue card shifts to the **end of the left half** (position 3).  
  - *Evidence:* Trajectory **H01**, steps 1–2.  
    - Step 1: `[R59, B54, B18, ...]` → `[B18, R59, B54, ...]` (B18 moves from position 3 to 1; B54 moves to 3).  
    - Step 2: `[B18, R59, B54, ...]` → `[B54, B18, R59, ...]` (B54 moves from position 3 to 1; B18 moves to 2).  

- **K2 (G - Green):**  
  When both green cards are in the **right half** (positions 4–6), pressing **K2** moves the **rightmost green card** to the **front** (position 1), and the other green card shifts to the **end of the right half** (position 5).  
  - *Evidence:* Trajectory **H01**, step 3.  
    - `[..., G23, R53, G93]` → `[G93, ..., G23, ...]` (G93 moves from position 6 to 1; G23 moves to 5).  

**Unresolved Cases:**  
- **K3 (B):** Behavior when blue cards are **split** (one in left, one in right) or both in the **right half**.  
- **K2 (G):** Behavior when green cards are **split** or both in the **left half**.  

**Applicability:**  
- Use the confirmed rules for **K3** (B) and **K2** (G) in states where their target colors are in the left or right halves, respectively.  
- Avoid assumptions about untested cases (e.g., split positions or cross-half scenarios).  

**Note:** The terminal reward in **H01** confirms that these rules, when applied sequentially, can achieve the goal. Further testing is required to validate edge cases.
