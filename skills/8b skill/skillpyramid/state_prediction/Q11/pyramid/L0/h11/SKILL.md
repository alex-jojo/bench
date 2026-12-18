---
name: state-prediction-q11-h11
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**
- **K1 (Red):**  
  - *BOTH_RIGHT (positions 4-6):* Move both Red cards to the left half (positions 1-3), swapping their order.  
    *Example:* Initial positions [4, 5] → [2, 4].  
  - *Unresolved:* No other cases observed for K1.

- **K2 (Green):**  
  - *BOTH_LEFT (positions 1-3):* Shift both Green cards to the right by one position.  
    *Example:* Initial positions [1, 2] → [2, 3].  
  - *SPLIT (one in left, one in right):* Swap their positions.  
    *Example:* Initial positions [3, 5] → [3, 5] (no change in positions, but other cards shifted).  
    *Note:* This may indicate a rule that swaps the two Green cards regardless of their positions, but evidence is inconclusive.

- **K3 (Blue):**  
  - *SPLIT (one in left, one in right):* Move the left Blue card to the right half (position 4) and the right Blue card to the left half (position 3).  
    *Example:* Initial positions [1, 4] → [1, 3]; [1, 3] → [4, 3]; [3, 5] → [4, 5].  
  - *Unresolved:* No cases for BOTH_LEFT or BOTH_RIGHT for K3.

**Observations from Trajectory H11:**  
- K1’s rule is confirmed for BOTH_RIGHT.  
- K2’s rule for BOTH_LEFT is supported, but SPLIT behavior is ambiguous.  
- K3’s SPLIT rule is inferred from multiple steps, but further testing is needed.  

**Unresolved Cases:**  
- K2’s SPLIT behavior may involve other actions (e.g., swapping or shifting).  
- K3’s rules for BOTH_LEFT/BOTH_RIGHT are untested.  

**Note:** This skill is based on the provided trajectory and may not generalize to all scenarios.
