---
name: state-prediction-q11-h01
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**
- **K1 (R):** When both R cards are in positions 4–6 (**BOTH_RIGHT**), swap positions 2 ↔ 5.  
  - *Evidence:* Step 3 of H01: R cards at positions 5 and 6 → swapped positions 2 and 5.  

- **K2 (G):**  
  - **BOTH_RIGHT (positions 4–6):** Rotate the queue left by 1 (move first element to end).  
    - *Evidence:* Step 1 of H01: G cards at positions 4 and 5 → moved first element (R89) to end.  
  - **SPLIT (one G in 1–3, one in 4–6):** Swap positions 4 ↔ 6.  
    - *Evidence:* Step 5 of H01: G cards at positions 1 and 6 → swapped positions 4 and 6.  

- **K3 (B):**  
  - **BOTH_LEFT (positions 1–3):** Swap positions 1 ↔ 4.  
    - *Evidence:* Step 2 of H01: B cards at positions 1 and 2 → swapped positions 1 and 4.  
  - **BOTH_RIGHT (positions 4–6):** Swap positions 3 ↔ 6.  
    - *Evidence:* Step 4 of H01: B cards at positions 4 and 5 → swapped positions 3 and 6.  

**Applicability:**  
- Rules apply only when the inspected color’s cards are in the specified case (**BOTH_LEFT**, **BOTH_RIGHT**, or **SPLIT**).  
- Actions are deterministic for tested cases.  

**Unresolved Cases:**  
- **K1 (R):** Behavior for **BOTH_LEFT** or **SPLIT** cases is untested.  
- **K2 (G):** Behavior for **BOTH_LEFT** is untested.  
- **K3 (B):** Behavior for **SPLIT** is untested.  

**Note:** A single trajectory cannot confirm or rule out rules for untested cases. Alternative explanations for unobserved scenarios remain possible.  

---  
*Trajectory H01 supports the above rules for Q11. Use with caution for untested scenarios.*
