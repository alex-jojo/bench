---
name: state-prediction-q02-h16
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B inspection):** When both B cards are in **SPLIT** positions (one in positions 1–3, one in 4–6), pressing K1 **swaps the left B to the front** and the right B to the second position.  
  *Evidence:* Step 3 (trajectory H16) moves B51 (position 4) to front and B70 (position 1) to position 2.

- **K3 (R inspection):** When both R cards are in **SPLIT** positions, pressing K3 **moves the right R to the end** (position 6).  
  *Evidence:* Step 2 (trajectory H16) moves R38 (position 4) to position 6.

- **K2 (G inspection):** When both G cards are in **BOTH_LEFT** positions (positions 1–3), pressing K2 **moves the right G to the end** (position 6).  
  *Evidence:* Step 1 (trajectory H16) moves G20 (position 3) to position 6.

**Applicability:**  
These rules apply to the observed configurations in trajectory H16. They are **not generalized** to untested cases (e.g., K1 with BOTH_LEFT or BOTH_RIGHT, K3 with BOTH_LEFT/BOTH_RIGHT, K2 with SPLIT).

**Unresolved Cases:**  
- Effects of K1 when B cards are BOTH_LEFT or BOTH_RIGHT.  
- Effects of K3 when R cards are BOTH_LEFT or BOTH_RIGHT.  
- Effects of K2 when G cards are SPLIT.  

**Caveat:** A single example does not confirm these rules as universal; further testing is required.
