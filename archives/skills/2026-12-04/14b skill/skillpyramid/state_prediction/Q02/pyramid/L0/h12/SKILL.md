---
name: state-prediction-q02-h12
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Key Behavior Rules:**
1. **K1 (B - Blue):**
   - **BOTH_LEFT**: When both blue cards are in positions 1-3, pressing K1 swaps the card at position 2 (left half) with the card at position 5 (right half).  
     *Observed in step 5 (trajectory H12): B63 and B17 in positions 1-3 → G56 (pos 2) swapped with R15 (pos 5).*
   - **SPLIT**: When blue cards are split (one in positions 1-3, one in 4-6), pressing K1 swaps the card at position 1 (left half) with the card at position 4 (right half).  
     *Observed in step 2 (trajectory H12): B17 in pos 3 (left) and B63 in pos 5 (right) → G56 (pos 1) and G97 (pos 4) swapped.*

2. **K2 (G - Green):**
   - **SPLIT**: When green cards are split (e.g., positions 1 and 4), pressing K2 swaps the card at position 3 (left half) with the card at position 6 (right half).  
     *Observed in step 1 (trajectory H12): G56 (pos 1) and G97 (pos 4) → R15 (pos 3) and B17 (pos 6) swapped.*
   - **BOTH_RIGHT**: When both green cards are in positions 4-6, pressing K2 swaps the card at position 1 (left half) with the card at position 4 (right half).  
     *Observed in step 6 (trajectory H12): G97 (pos 4) and G56 (pos 5) → B63 (pos 1) and G97 (pos 4) swapped.*

3. **K3 (R - Red):**
   - **SPLIT**: When red cards are split (e.g., positions 3 and 6), pressing K3 swaps the card at position 4 (right half) with the card at position 5 (right half).  
     *Observed in step 7 (trajectory H12): R15 (pos 3) and R37 (pos 6) → B17 (pos 4) and R37 (pos 5) swapped.*

**Unresolved Cases:**
- **K1 (B - Blue)**: No observations for **BOTH_RIGHT** (both blue cards in positions 4-6).
- **K2 (G - Green)**: No observations for **BOTH_LEFT** (both green cards in positions 1-3).
- **K3 (R - Red)**: No observations for **BOTH_LEFT** or **BOTH_RIGHT** (both red cards in positions 1-3 or 4-6).

**Applicability:**
- Use the above rules for the observed cases. For untested scenarios (e.g., K1 with BOTH_RIGHT), avoid assumptions and test empirically.
