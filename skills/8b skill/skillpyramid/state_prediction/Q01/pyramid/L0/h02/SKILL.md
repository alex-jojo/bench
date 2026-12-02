---
name: state-prediction-q01-h02
description: |
  Skill:
---

### Skill:  
**Rule**: Pressing a key swaps the two cards of its color if they are in the same half (both_left or both_right). When split, pressing **K1** or **K2** swaps the cards, while pressing **K3** moves the right card to the end.  

**Applicability**:  
- **Both_left/both_right**: Swapping occurs for all keys (confirmed in H02: K1 swaps R cards in both_left, K2 swaps B cards in both_right).  
- **Split**:  
  - **K1/K2**: Swapping occurs (e.g., K2 swaps B cards in split case in H02).  
  - **K3**: Moves the right card to the end (confirmed in H02: G61 (position 5) moved to end).  

**Unresolved Cases**:  
- The split behavior for **K3** (moving right card to end) may not generalize to other split scenarios.  
- The split behavior for **K1/K2** (swapping) may not apply universally (e.g., if cards are in different positions).  

**Evidence**:  
- **H02**: K1 (both_left) swaps R cards, K3 (split) moves G right to end, K2 (both_right and split) swaps B cards.  
- **Terminal Reward**: Goal achieved via these rules.  

**Note**: This skill is provisional and applies only to the observed cases in H02. Other scenarios may require additional testing.
