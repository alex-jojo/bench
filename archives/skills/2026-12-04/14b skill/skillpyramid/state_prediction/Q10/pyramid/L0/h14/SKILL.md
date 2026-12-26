---
name: state-prediction-q10-h14
description: |
  Provisional Skill for Instance Q10
---

### Provisional Skill for Instance Q10

**Supported Rules:**
- **K3 (Red):**  
  When both red cards are **SPLIT** (one in positions 1–3, one in 4–6), pressing **K3** moves them to **positions 1 and 3** (BOTH_LEFT).  
  *Evidence:*  
  - Trajectory H14, Step 2: Initial split positions (2 and 5) → after press, red cards at 1 and 3.  
  - Step 1: Initial split (1 and 4) → after press, split (2 and 5), but subsequent press (Step 2) resolves to BOTH_LEFT.  

- **K2 (Blue):**  
  When both blue cards are **SPLIT** (one in positions 1–3, one in 4–6), pressing **K2** moves them to **positions 3 and 6**.  
  *Evidence:*  
  - Trajectory H14, Step 4: Initial split (2 and 4) → after press, blue cards at 3 and 6.  

- **K1 (Green):**  
  When both green cards are **BOTH_RIGHT** (positions 4–6), pressing **K1** moves the first green card in the right half to the **end** (position 6).  
  *Evidence:*  
  - Trajectory H14, Step 3: Green cards at 4 and 6 → after press, green cards at 5 and 6.  
  - Step 5: Green cards at 4 and 6 → after press, green cards at 5 and 6.  

**Unresolved Cases:**  
- **K3 (Red):** The exact rule for **SPLIT** → **BOTH_LEFT** is confirmed, but intermediate steps (e.g., Step 1) suggest inconsistent movement (split → split → BOTH_LEFT). This may require further data to confirm consistency.  
- **K1 (Green):** The rule for **BOTH_RIGHT** appears to move the first green card in the right half to the end, but the second green card’s behavior is unclear (e.g., does it stay or swap?).  

**Applicability:**  
- Use **K3** to consolidate red cards into the first half when split.  
- Use **K2** to move blue cards to positions 3 and 6 when split.  
- Use **K1** to finalize green card positions by moving the first green card in the right half to position 6.  

**Trajectory ID:** H14  
**Observations:** Confirmed behavior for K2 (split → 3/6), K1 (BOTH_RIGHT → end), and K3 (split → BOTH_LEFT).
