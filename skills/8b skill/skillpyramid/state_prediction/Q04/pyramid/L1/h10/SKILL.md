---
name: state-prediction-q04-h10
description: |
  Provisional Skill: Card Rearrangement Rules for K1, K2, K3 with Reused SPLIT Operation
---

# Provisional Skill: Card Rearrangement Rules for K1, K2, K3

## Supported Rules
1. **K2 (G) - BOTH_LEFT**: When both G cards are in positions 1–3, pressing K2 moves them to positions 4–6 (right half).  
   - *Evidence*: Trajectory H10, Step 1: G cards moved from positions 2–3 to 3–4.  
2. **K2 (G) - SPLIT**: When G cards are split (one in 1–3, one in 4–6), pressing K2 moves both to the right half.  
   - *Evidence*: Trajectory H10, Step 5: G cards moved from positions 3–4 to 5–6.  
3. **K1 (R) - SPLIT**: [reuse skill: split-case-right-to-left | when: K1 pressed in SPLIT configuration | provides: moves right card to left half]  
   - *Evidence*: Trajectory H10, Step 3: R95 (position 4) moved to position 3.  
4. **K3 (B) - SPLIT**: Pressing K3 has no observable effect when B cards are split.  
   - *Evidence*: Trajectory H10, Step 2 and Step 7: B cards remained in positions 1 and 5/3.  

## Unresolved Cases
- **K2 (G) - BOTH_RIGHT**: No evidence exists for how pressing K2 affects G cards when both are in positions 4–6.  
- **K1 (R) - BOTH_LEFT**: Pressing K1 when R cards are in positions 1–3 leaves the queue unchanged (Trajectory H10, Step 4).  
- **K3 (B) - BOTH_LEFT/BOTH_RIGHT**: No observed effects for B cards in fully left or right halves.  

## Applicability
- Rules apply only to the observed cases in H10. Other configurations (e.g., K3 in BOTH_LEFT) remain untested.  
- The terminal reward of 0 indicates the trajectory failed to reach the goal within 8 steps, but individual steps may still be valid.  

## Notes
- The skill delegates the SPLIT case rearrangement to `split-case-right-to-left` for consistent behavior.  
- Unresolved cases require further experimentation to validate or refute.  
- Assumes consistent behavior across keys and colors as observed in trajectories.
