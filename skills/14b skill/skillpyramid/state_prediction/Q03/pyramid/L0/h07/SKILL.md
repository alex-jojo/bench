---
name: state-prediction-q03-h07
description: |
  Provisional Skill for Instance Q03
---

### Provisional Skill for Instance Q03

**Observed Rules from Trajectory H07:**

1. **K1 (G):**
   - **BOTH_RIGHT (G cards in positions 4-6):**  
     Swaps the second element of the left half (position 2) with the third element of the left half (position 3).  
     *Example:* Step 1: `["B65", "R69", "B40", ...]` → `["B65", "B40", "G20", ...]` (R69 ↔ B40).  
   - **SPLIT (G cards in positions 3 and 4):**  
     Swaps the first element (position 1) with the left G card (position 3).  
     *Example:* Step 5: `["B40", "R69", "G20", ...]` → `["G20", "R69", "B40", ...]` (B40 ↔ G20).  

2. **K2 (R):**  
   - **BOTH_RIGHT (R cards in positions 5-6):**  
     Swaps the second element of the left half (position 2) with the sixth element (position 6).  
     *Example:* Step 2: `["B65", "B40", ..., "R99", "R69"]` → `["B65", "R69", ..., "R99", "B40"]` (B40 ↔ R69).  
   - **SPLIT (R cards in positions 2 and 5):**  
     Swaps the second element (position 2) with the third element (position 3).  
     *Example:* Step 6: `["G20", "R69", "B40", ...]` → `["B40", "G20", "R69", ...]` (R69 ↔ B40).  

3. **K3 (B):**  
   - **SPLIT (B cards in positions 1 and 6):**  
     Moves the left B card (position 1) to the end (position 6) and the right B card (position 6) to the fifth position.  
     *Example:* Step 3: `["B65", ..., "B40"]` → `["R69", ..., "B40", "B65"]` (B65 ↔ B40).  

**Applicability:**  
- These rules apply to the observed cases in H07.  
- **Unresolved Cases:**  
  - K1's behavior when G cards are in the left half (BOTH_LEFT) is not tested in H07.  
  - K2's behavior when R cards are in the left half (BOTH_LEFT) is untested.  
  - K3's behavior when B cards are in the left or right halves (BOTH_LEFT/BOTH_RIGHT) is untested.  

**Note:** A single trajectory cannot confirm universal rules. These observations are provisional and subject to refinement with additional data.
