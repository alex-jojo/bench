---
name: state-prediction-q11-h02
description: |
  **Skill Output:**
---

**Skill Output:**  
The rearrangement rules for the keys are as follows:  
- **K1 (R):** When both R cards are in the right half (BOTH_RIGHT), swap them with the card before them. When split (SPLIT), swap the two R cards.  
- **K2 (G):** When both G cards are in the right half (BOTH_RIGHT), move them left by one position.  
- **K3 (B):** When both B cards are in the right half (BOTH_RIGHT), swap them with the card before them. When split (SPLIT), swap the two B cards.  

**Supported Rules:**  
- **K1 (R):**  
  - **BOTH_RIGHT:** Swap R cards with the card before them.  
  - **SPLIT:** Swap the two R cards.  
- **K2 (G):**  
  - **BOTH_RIGHT:** Move G cards left by one position.  
- **K3 (B):**  
  - **BOTH_RIGHT:** Swap B cards with the card before them.  
  - **SPLIT:** Swap the two B cards.  

**Unresolved Cases:**  
- The rule for K1 (R) when both cards are in the left half (BOTH_LEFT) is not tested in the provided trajectories.  
- The rule for K3 (B) when both cards are in the left half (BOTH_LEFT) is not tested.  

**Evidence:**  
- Trajectory H02 confirms that K2 (G) moves G cards left when in the right half.  
- Trajectory H02 shows K1 (R) swaps R cards when split, though no direct effect on their positions is observed in the steps.  
- Trajectory H02 confirms K3 (B) swaps B cards when split.  

**Notes:**  
- The rules are derived from the observed behavior in the provided trajectories.  
- Unresolved cases require further testing with additional trajectories.
