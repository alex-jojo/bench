---
name: state-prediction-q03-h19
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules:**

- **K1 (G):**  
  When the two **G** cards are **SPLIT** (one in positions 1–3, one in 4–6), **swap the first card (position 1) with the leftmost G card** (e.g., position 3 in trajectory H19's first step).  
  - *Evidence:* Trajectory H19, step 1: `[B24, R39, G59, R81, B38, G44]` → `[G59, R39, B24, R81, B38, G44]`.

- **K3 (B):**  
  - **BOTH_LEFT:** When the two **B** cards are in positions 1–3, **swap positions 3 and 5**.  
    - *Evidence:* Trajectory H19, step 4: `[B24, R81, B38, G44, G59, R39]` → `[B24, R81, G59, G44, B38, R39]`.  
  - **SPLIT:** When the two **B** cards are split (one in 1–3, one in 4–6), **swap the left B with position 2** and the right B with **position 4**.  
    - *Evidence:* Trajectory H19, step 2: `[G59, R39, B24, R81, B38, G44]` → `[R39, B24, R81, B38, G44, G59]`.  

**Unresolved Cases:**  
- **K3 (B) when SPLIT with B in positions 1 and 5:** Trajectory H19, step 5, shows an unexplained transformation: `[B24, R81, G59, G44, B38, R39]` → `[R81, G59, G44, B38, R39, B24]`. This does not align with the observed SPLIT rule (swap positions 2 and 4). Alternative explanations (e.g., swapping positions 1–2 and 5–6) are possible but untested.  

**Applicability:**  
- Rules for **K1** and **K3** are supported by multiple steps in H19.  
- **K2 (R)** is untested in this trajectory.  

**Limitations:**  
- No evidence for **K2** or cases where **K1** encounters **BOTH_LEFT** or **BOTH_RIGHT** G cards.  
- The fifth step of H19 introduces an untested variation for **K3**.  

**Skill Summary:**  
Use **K1** to swap position 1 with the leftmost G when G is split. Use **K3** to swap positions 3 and 5 when B is BOTH_LEFT, or swap positions 2 and 4 when B is SPLIT. Avoid assuming universal rules for untested cases.
