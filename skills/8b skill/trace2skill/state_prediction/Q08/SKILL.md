# Complete skill directory

## File SKILL.md

---
name: q08-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Color Mapping
- K1 → Green (G)
- K2 → Red (R)
- K3 → Blue (B)
Never use keys for unintended colors. For example, K1 must never manipulate R/B cards.

### Position Verification
Before pressing a key, explicitly check the positions of the target color's cards to determine the case (BOTH_LEFT, BOTH_RIGHT, SPLIT). For SPLIT cases, ensure rearrangement only affects inspected color cards. If queue remains unchanged, re-evaluate the case or adjust action to avoid budget waste.

### Split Case Handling
When both inspected color cards are in split positions (1-3 and 4-6):
- **K1 (G)**: Move both G cards to right half (positions 4-6)
- **K2 (R)**: Swap both R cards (positions 1↔4, 2↔5, 3↔6)
- **K3 (B)**: Move right-half B card to left half (e.g., position 5→2)

### Color-Specific Rearrangement Rules
- **K1 (G)**:
  - BOTH_LEFT → Move both cards leftward
  - SPLIT → Avoid action
  - BOTH_RIGHT → Move leftward toward center
- **K2 (R)**:
  - BOTH_LEFT → Swap left R to right (position 1→2, 3→4)
  - SPLIT → Prioritize card closer to target
  - BOTH_RIGHT → Move rightward
- **K3 (B)**:
  - BOTH_LEFT → Swap left B to right (position 1→2, 3→4)
  - SPLIT → Prioritize right-half card movement
  - BOTH_RIGHT → Swap right B to left (position 5→4, 6→3)

### Prioritization Checklist
1. Verify high-priority cards (e.g., G75) are in target proximity before general rearrangement
2. Avoid key presses on SPLIT positions unless necessary
3. Track card movement direction relative to target positions

### Validation Check
- Always verify both cards of inspected color post-action
- Cross-check pre/post states for alignment with target order


## Transition rules

### Reference Links
- [transition-rule-evidence.md](references/transition-rule-evidence.md): Detailed case analysis and validation steps
- [iterative-adjustment.md](references/iterative-adjustment.md): Best practices for persistent key usage

- [transition-rules](references/transition-rules.md)

## File references/iterative-adjustment.md

## Iterative Adjustment Strategy
1. Use same key repeatedly until state stabilizes.
2. Monitor subtle shifts in card positions across halves.
3. Combine with split/both-half rules for precise alignment.
4. Prioritize keys with confirmed effective rearrangement patterns (e.g., K2 for B).

## File references/transition-rule-evidence.md

## Transition Rule Evidence
### Split Case
- Move right card to left half to align with target order. Example: B in positions 2 and 5 → swap 5→2.
### Both-Half Repositioning
- Flip cards to opposite half for incremental progress. Example: G in 4-6 → move to 1-3.
### Validation
Always cross-check pre/post states for both cards of inspected color.

## File references/transition-rules.md

# Transition Rules

## Case-Based Rearrangement
1. **Identify case**: Check positions of target color's two cards:
   - BOTH_LEFT: Both in positions 1-3
   - BOTH_RIGHT: Both in positions 4-6
   - SPLIT: One in each half
2. **Apply key rule**: Use inspection_colors (K1→G, K2→R, K3→B) to determine target color. Apply fixed rearrangement:
   - **SPLIT**: Press key to move right-half card to left half (e.g., position 5→2)
   - **BOTH_LEFT/BOTH_RIGHT**: Press key to split cards (e.g., BOTH_RIGHT→one card moves to left half)
3. **Systematic shifting**: Repeatedly press same key for incremental progress

## Movement Prioritization
- Address high-priority cards first (e.g., B89 in position 2)
- For split cases, prioritize right-half card movement
- For BOTH_LEFT, move cards rightward to create space

