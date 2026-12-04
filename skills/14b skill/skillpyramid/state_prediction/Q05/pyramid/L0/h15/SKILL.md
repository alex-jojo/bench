---
name: state-prediction-q05-h15
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Key Rules Observed:**

1. **K1 (B) - Both Blue Cards in Right Half (Positions 4–6):**  
   - **Action:** Swap position 1 with position 4.  
   - **Evidence:** In trajectory H15, initial queue `[R27, R60, G8, G85, B90, B69]` → after K1, `[G85, R27, R60, G8, B90, B69]`. Position 1 (R27) and position 4 (G85) swapped.

2. **K2 (R) - Both Red Cards in Left Half (Positions 1–3):**  
   - **Action:** Swap position 1 with position 6.  
   - **Evidence:** In trajectory H15, queue `[G85, R27, R60, G8, B90, B69]` → after K2, `[B69, G85, R27, R60, G8, B90]`. Position 1 (G85) and position 6 (B69) swapped.

3. **K3 (G) - Green Cards Split (One in Left, One in Right):**  
   - **Action:** Move leftmost green to position 1, rightmost green to position 3.  
   - **Evidence:** In trajectory H15, queue `[B69, G85, R27, R60, G8, B90]` → after K3, `[G8, B69, G85, R27, R60, B90]`. G8 (position 5) moved to 1, G85 (position 2) moved to 3.

4. **K3 (G) - Both Green Cards in Left Half (Positions 1–3):**  
   - **Action:** Swap positions 1 and 2.  
   - **Evidence:** In trajectory H15, queue `[G8, B69, G85, R27, R60, B90]` → after K3, `[G8, G85, R27, R60, B90, B69]`. Positions 1 (G8) and 2 (B69) swapped.

---

**Unresolved Cases:**  
- No evidence for K1 when blue cards are split or both in left.  
- No evidence for K2 when red cards are split or both in right.  
- No evidence for K3 when both green cards are in right half.  

**Applicability:**  
- Rules apply only to the observed conditions in trajectory H15.  
- Actions may vary in untested scenarios.  

**Cited Trajectory:** H15 (steps 1–4).
