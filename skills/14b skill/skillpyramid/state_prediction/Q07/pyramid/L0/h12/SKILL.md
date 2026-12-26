---
name: state-prediction-q07-h12
description: |
  Skill for Instance Q07
---

### Skill for Instance Q07

**Supported Rules:**
- **K1 (B):** When both B cards are in the left half (positions 1–3), **swap positions 1 and 4**.  
  *Evidence:* Trajectory H12, Step 1: `["B65","R50","B13","R62","G52","G56"]` → `["R62","B65","R50","B13","G52","G56"]`.

- **K2 (R):**  
  - When both R cards are in the left half (positions 1–3), **swap positions 1 and 5**.  
    *Evidence:* Trajectory H12, Step 3: `["R62","B65","R50","G52","G56","B13"]` → `["G56","B65","R50","G52","R62","B13"]`.  
  - When R cards are split (one in left, one in right), **move the left R to position 2 and the right R to position 5**.  
    *Evidence:* Trajectory H12, Steps 4–5:  
      - Step 4: `["G56","B65","R50","G52","R62","B13"]` → `["R62","G56","B65","R50","G52","B13"]`.  
      - Step 5: `["R62","G56","B65","R50","G52","B13"]` → `["G52","R62","G56","B65","R50","B13"]`.

- **K3 (G):** When both G cards are in the right half (positions 4–6), **move the fourth card to position 6, and the fifth and sixth cards to positions 4 and 5**.  
  *Evidence:* Trajectory H12, Step 2: `["R62","B65","R50","B13","G52","G56"]` → `["R62","B65","R50","G52","G56","B13"]`.

**Unresolved Cases:**  
- No evidence for K1 when B cards are split or both in the right.  
- No evidence for K3 when G cards are split or both in the left.  
- No evidence for K2 when both R cards are in the right.  

**Applicability:**  
Use the above rules for the observed branches (BOTH_LEFT, SPLIT, BOTH_RIGHT) and keys. Avoid assumptions about untested cases.
