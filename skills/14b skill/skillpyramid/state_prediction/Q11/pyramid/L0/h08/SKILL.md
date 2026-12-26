---
name: state-prediction-q11-h08
description: |
  Skill for Instance Q11
---

### Skill for Instance Q11

**Supported Rules:**
- **K2 (G):** When both G cards are in the right half (positions 4–6), the first card in the queue is moved to the end.  
  *Evidence:* Trajectory H08, Step 2: `["B63","R37","R95","B47","G73","G99"]` → `["R37","R95","B47","G73","G99","B63"]`. The first card `B63` moved to the end.

- **K3 (B):** When both B cards are split (one in left half, one in right half), the first R card (position 2) moves to the end, and the B cards shift to the front.  
  *Evidence:* Trajectory H08, Step 5: `["R37","R95","B47","B63","G73","G99"]` → `["R37","B47","B63","G73","G99","R95"]`. `R95` (position 2) moved to the end; B cards shifted to positions 2–3.

- **K1 (R):** When both R cards are in the left half (positions 2–3), the right half (positions 4–6) is rotated left by one.  
  *Evidence:* Trajectory H08, Step 1: `["B63","R37","R95","G99","B47","G73"]` → `["B63","R37","R95","B47","G73","G99"]`. Right half `[G99, B47, G73]` → `[B47, G73, G99]`.  
  *Unresolved:* No change occurs when R cards are in positions 1–2 (Step 3 and Step 4), suggesting the rule may depend on specific R card positions, but this is untested.

**Unresolved Cases:**
- K1's behavior when R cards are in positions 1–2 (e.g., Step 3 and Step 4) is inconsistent with the observed rule for positions 2–3. This requires further testing to confirm if the rule depends on R card positions or other factors.  
- No other instances of K1 with BOTH_LEFT or SPLIT branches are provided, so the full rule remains partially unverified.  

**Applicability:**  
Use the confirmed rules for K2 and K3. For K1, apply the rotation-left rule only when R cards are in positions 2–3 (BOTH_LEFT). Avoid assuming the same rule applies when R cards are in positions 1–2.
