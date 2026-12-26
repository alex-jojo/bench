---
name: state-prediction-q04-h16
description: |
  Provisional Skill: Key Press Effects Based on Card Positioning with Shared SPLIT Case Handling
---

### Provisional Skill: Key Press Effects Based on Card Positioning with Shared SPLIT Case Handling

**Supported Rules:**
1. **K1 (Red):** When both red cards are in the **left half** (positions 1-3), pressing K1 has **no observable effect** on the queue.  
   - *Example:* In steps 2, 4, and 5, pressing K1 when both red cards were in the left half left the queue unchanged.  
   - *Unresolved:* The lack of change may indicate a no-op, but it could also reflect an untested rule (e.g., swapping cards in a way that cancels out).

2. **K2 (Green):** When both green cards are in the **right half** (positions 4-6), pressing K2 swaps their positions.  
   - *Example:* In trajectory H16, initial green cards were at positions 3 (left) and 6 (right) → split. However, after pressing K2, green cards moved to positions 5 and 6 (both right). This suggests a rule for **split** cases: [reuse skill: split-case-right-to-left | when: split case | provides: right card relocation]  
   - *Unresolved:* The initial split case (positions 3 and 6) resulted in a right-half-only configuration, but the exact mechanism (e.g., swapping or shifting) is unclear.

3. **K3 (Blue):** When blue cards are **split** (one in left, one in right), pressing K3 moves the **right blue card** to the left half.  
   - *Example:* In step 3, blue cards were at positions 2 (left) and 6 (right) → after pressing K3, the right blue card (position 6) moved to position 4 (left).  
   - *Unresolved:* In step 6, blue cards were at positions 2 (left) and 5 (right) → pressing K3 had no effect. This may indicate exceptions or untested rules for split cases.

**Applicability & Unresolved Cases:**  
- The rules above are derived from observed transitions in trajectory H16.  
- **Untested Possibilities:**  
  - For K1, what happens when both red cards are split?  
  - For K2, what happens when both green cards are split (e.g., positions 2 and 5)?  
  - For K3, why did step 6 have no effect despite a split?  
- **Evidence Rules Out:**  
  - K1 has no effect when both red cards are in the left half (confirmed by multiple steps).  
  - K3 moves the right blue card to the left half in split cases (confirmed in step 3).  

**Conclusion:**  
This skill outlines the observed effects of K1, K2, and K3 based on card positioning. However, untested cases (e.g., split positions for K1 or K2) require further validation.
