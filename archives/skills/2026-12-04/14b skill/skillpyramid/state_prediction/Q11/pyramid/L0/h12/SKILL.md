---
name: state-prediction-q11-h12
description: |
  Skill: Card Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Card Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
- **K3 (B):** When both blue cards are **split** (one in positions 1–3, one in 4–6), pressing K3 moves the **left blue card to position 3** and the **right blue card to position 6**.  
  - *Evidence:* Steps 1–3 of trajectory H12 (split → positions 3 and 6).  
- **K2 (G):** When both green cards are in the **left half** (positions 1–3), pressing K2 moves them to **positions 2 and 4**.  
  - *Evidence:* Step 4 of H12 (positions 1 and 3 → 2 and 4).  
- **K1 (R):** When both red cards are **split**, pressing K1 swaps the **first card with the third card** (e.g., positions 1 and 3 → positions 3 and 1).  
  - *Evidence:* Final step of H12 (split reds at positions 2 and 5 → red at position 3 after press).  

**Unresolved Cases:**
- **K3 (B):** No evidence for **BOTH_LEFT** or **BOTH_RIGHT** cases.  
- **K2 (G):** No evidence for **split** or **BOTH_RIGHT** cases.  
- **K1 (R):** No evidence for **BOTH_LEFT** or **BOTH_RIGHT** cases.  

**Applicability:**  
Use the above rules when the observed card distribution matches the condition (e.g., split, left, or right). Avoid assuming effects for untested cases (e.g., K3 on BOTH_RIGHT).  

**Untested Possibilities:**  
- K3 may have different rules for **BOTH_LEFT** or **BOTH_RIGHT**.  
- K2/K1 may have distinct effects for split or same-half cases.  

**Trajectory Cited:** H12 (steps 1–6).
