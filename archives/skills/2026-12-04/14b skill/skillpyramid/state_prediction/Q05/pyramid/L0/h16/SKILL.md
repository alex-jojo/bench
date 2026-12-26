---
name: state-prediction-q05-h16
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Observed Rules:**
1. **K3 (G) - BOTH_LEFT (G cards in positions 1–3):**  
   - When both G cards are in the left half (e.g., positions 1 and 2), pressing K3 moves the second G to the end (position 6) and swaps the first G with the first R card (e.g., step 6: G5 moved from position 2 to 6, R90 moved to position 2).  
   - *Evidence:* Step 6: `["G30", "G5", "R90", "R99", "B61", "B52"]` → `["G30", "R90", "R99", "B61", "B52", "G5"]`.

2. **K3 (G) - SPLIT (G cards in left and right halves):**  
   - When G cards are split (e.g., positions 3 and 6), pressing K3 moves the left G to position 4 and swaps the right G with the leftmost B (e.g., step 1: G5 moved from 3→4, B52 and B61 swapped).  
   - *Evidence:* Step 1: `["B52", "R90", "G5", "R99", "B61", "G30"]` → `["B61", "B52", "R90", "G5", "R99", "G30"]`.

3. **K3 (G) - BOTH_RIGHT (G cards in positions 4–6):**  
   - When both G cards are in the right half (e.g., positions 4 and 6), pressing K3 moves the left G to the front (position 1) and swaps the right G with the leftmost B (e.g., step 3: G5 moved from 4→1, B61 moved from 1→4).  
   - *Evidence:* Step 3: `["B61", "B52", "R99", "G5", "R90", "G30"]` → `["G5", "B52", "R99", "B61", "R90", "G30"]`.

4. **K1 (B) - BOTH_LEFT (B cards in positions 1–3):**  
   - When both B cards are in the left half (e.g., positions 1 and 2), pressing K1 swaps the third and fifth cards (e.g., step 2: R90 and R99 swapped).  
   - *Evidence:* Step 2: `["B61", "B52", "R90", "G5", "R99", "G30"]` → `["B61", "B52", "R99", "G5", "R90", "G30"]`.

5. **K2 (R) - SPLIT (R cards in positions 3 and 5):**  
   - When R cards are split, pressing K2 moves the right R to position 2 and swaps the left R with the second G (e.g., step 4: R90 moved from 5→2, G5 moved from 4→5).  
   - *Evidence:* Step 4: `["G5", "B52", "R99", "B61", "R90", "G30"]` → `["G5", "R90", "R99", "B61", "B52", "G30"]`.

6. **K2 (R) - BOTH_LEFT (R cards in positions 2–3):**  
   - When both R cards are in the left half, pressing K2 swaps the first two cards (G30 and G5) and moves the R cards to positions 2–3 (e.g., step 5: G30 and G5 swapped, R90 and R99 remained).  
   - *Evidence:* Step 5: `["G5", "R90", "R99", "B61", "B52", "G30"]` → `["G30", "G5", "R90", "R99", "B61", "B52"]`.

---

**Unresolved Cases:**
- **K1 (B) - SPLIT/BOTH_RIGHT:** No observations test K1's behavior when B cards are split or in the right half.
- **K2 (R) - BOTH_RIGHT:** No observations test K2's behavior when R cards are in the right half.
- **K3 (G) - SPLIT/BOTH_RIGHT:** While patterns are observed, the exact mechanics (e.g., whether swaps are deterministic or depend on other factors) remain partially ambiguous.

**Applicability:**
- The above rules apply **only when the observed conditions match** (e.g., specific positions of the inspected color).  
- **Unconfirmed** whether these rules hold universally or if exceptions exist (e.g., different rearrangements in other states).  

**Trajectory Evidence:**
- **H16** confirms the above rules for K1, K2, and K3 under specific split/both cases.  
- **No reward** indicates the goal was not reached within the budget, but intermediate steps align with the derived rules.
