---
name: state-prediction-q04-h19
description: |
  Skill: Q04 Card Rearrangement Rules
---

### Skill: Q04 Card Rearrangement Rules

**Observed Rules for Key Presses:**

- **K3 (B):**
  - **SPLIT (B in positions 1/4):** Swap the B in the second half (position 4) with the G in the second half (position 6).  
    *Example: H19 Step 1: B27 (pos 4) ↔ G29 (pos 6).*
  - **BOTH_RIGHT (B in positions 4/5):** Swap the B cards with G cards in positions 3 and 6.  
    *Example: H19 Step 6: B27 (pos 4) ↔ G29 (pos 3), B88 (pos 5) ↔ G46 (pos 6).*

- **K2 (G):**
  - **SPLIT (G in positions 2/4):** Swap the G in the second half (position 4) with the R in the second half (position 5).  
    *Example: H19 Step 2: G29 (pos 4) ↔ R58 (pos 5).*
  - **BOTH_LEFT (G in positions 2/3):** Swap the second G (position 3) with the R in the second half (position 4).  
    *Example: H19 Step 4: G29 (pos 3) ↔ R58 (pos 4).*

- **K1 (R):**
  - **SPLIT (R in positions 3/5):** Move the R in the first half (position 3) to the front and the R in the second half (position 5) to position 4.  
    *Example: H19 Step 3: R44 (pos 3) → pos 1, R58 (pos 5) → pos 4.*
  - **BOTH_LEFT (R in positions 1/2):** Swap the G in position 4 with the B in position 5.  
    *Example: H19 Step 5: G46 (pos 4) ↔ B88 (pos 5).*

**Unresolved Cases:**
- **K1 (R):** No evidence for **BOTH_RIGHT** (both R cards in the second half).  
- **K2 (G):** No evidence for **BOTH_RIGHT** (both G cards in the second half).  
- **K3 (B):** No evidence for **BOTH_LEFT** (both B cards in the first half).

**Application:**  
Use the above rules for the observed branches. For untested branches (e.g., K1/BOTH_RIGHT), avoid assumptions and treat as unresolved.
