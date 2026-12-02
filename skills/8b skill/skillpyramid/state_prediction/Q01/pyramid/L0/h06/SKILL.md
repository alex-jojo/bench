---
name: state-prediction-q01-h06
description: |
  Skill: Pressing a key swaps the two cards of its color.
---

```markdown
## Skill: Pressing a key swaps the two cards of its color.

### Supported Rules
- **Action Effect**: Pressing a key (K1, K2, K3) swaps the two cards of its associated color (R, B, G) in the queue, regardless of their initial positions.
- **Applicability**: This rule applies when both cards of the target color are present in the queue. The same key and case (e.g., both cards in left/right half or split) consistently use the same rearrangement rule.

### Observations from Trajectory H06
1. **K2 (B)**: Initially, B cards were at positions 2 (B1) and 4 (B40). Pressing K2 swapped them to positions 4 and 2.  
2. **K1 (R)**: R cards were at positions 1 (R13) and 6 (R96). Pressing K1 swapped them to positions 6 and 1, then back to 1 and 6.  
3. **K3 (G)**: G cards were at positions 3 (G34) and 6 (G89). Pressing K3 swapped them to positions 6 and 3.  

### Unresolved Cases
- **Split Case**: The rule applies to split positions (e.g., B cards in positions 2 and 4), but no evidence exists for cases where both cards are in the same half (e.g., both left or both right).  
- **Untested Possibility**: If both cards of a color are in the same half, the swap might still occur, but this requires further validation.  

### Citation
- Trajectory H06 demonstrates consistent swapping of color pairs via key presses, supporting the rule. No contradictions are observed in the recorded steps.  
```
