---
name: state-prediction-q11-h08
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Supported Rules:**

- **K1 (R):**  
  When both red cards are in the **left half** (positions 1–3), pressing K1 **rotates the right half (positions 4–6) left by one step**.  
  *Evidence:*  
  - Step 1: `[G99, B47, G73]` → `[B47, G73, G99]` (positions 4–6).  
  - Step 3: `[G73, G99, B63]` → `[G99, B63, G73]` (positions 4–6).  
  - Step 4: `[G99, B63, G73]` → `[B63, G73, G99]` (positions 4–6).  

- **K2 (G):**  
  When both green cards are in the **right half** (positions 4–6), pressing K2 **rotates the entire queue left by one step**.  
  *Evidence:*  
  - Step 2: `[B63, R37, R95, B47, G73, G99]` → `[R37, R95, B47, G73, G99, B63]`.  

- **K3 (B):**  
  When the two blue cards are **split** (one in left half, one in right half), pressing K3 **moves the left blue card to position 2, the right blue card to position 3, and the card originally at position 2 to position 6**.  
  *Evidence:*  
  - Step 5: `[R37, R95, B47, B63, G73, G99]` → `[R37, B47, B63, G73, G99, R95]`.  

**Unresolved Cases:**  
- The rule for **K3 (B)** when the blue cards are split is based on a single observation (step 5). No other trajectories confirm or refute this behavior.  
- The effect of **K1 (R)** when red cards are **split** or **both in the right half** is untested.  
- The effect of **K2 (G)** when green cards are **split** or **both in the left half** is untested.  

**Applicability:**  
- Use the confirmed rules for K1 and K2 in states matching their conditions.  
- For K3, apply the observed split behavior if blue cards are split, but treat other cases as untested.  

**Trajectory Reference:**  
- Trajectory `H08` (steps 1–5) confirms the rules for K1 and K2, and provides partial evidence for K3.
