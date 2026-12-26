# Complete skill directory

## File SKILL.md

---
name: q04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

## Reference Material

For detailed case examples and rule validation patterns, see: [Transition Rule Evidence](references/transition-rule-evidence.md)

## Sequential Color Grouping Strategy
Use keys in the order K1 → K2 → K3 to systematically resolve splits. Prioritize right-half targets first (e.g., K1 for R, then K2 for G, then K3 for B) to align with goal structures where red/blue occupy the left half.

## Iterative Key Reuse for Fine-Tuning
Reusing the same key multiple times can refine positions incrementally. After initial large-scale rearrangements, apply the same key again for targeted adjustments (e.g., K3 twice to perfect B card placement).

## Validation Checkpoints
1. Before pressing any key, verify card positions match the color's inspection rule.
2. For BOTH_RIGHT cases, confirm the swap affects the leftmost card, not the color's own positions.
3. When SPLIT is detected, cross-reference with the specific key's known swap pattern.

## Same-Half Color Behavior
When both cards are in the same half:
1. If adjacent, pressing the key swaps them with neighboring positions (as seen with K2 (G) in step 4).
2. If non-adjacent in the same half, pressing the key may leave the queue unchanged.

## Case-Specific Constraints
- **SPLIT**: Swap target color cards between halves while maintaining relative order (e.g., positions 2↔5 and 4↔3 for B cards). Do not involve non-target colors.
- **BOTH_LEFT**: Rearrange only cards in positions 1-3 (target color cards). Do not alter positions 4-6.
- **BOTH_RIGHT**: Rearrange only cards in positions 4-6 (target color cards). Do not alter positions 1-3.

## Key Consistency
Each key's action depends solely on the inspected color's card positions. K1 (R), K2 (G), K3 (B) must follow their respective case rules without cross-color interference. Verify actions against this constraint before executing.

## Key-Specific Transition Rules

Apply these precise rules based on the key pressed and card distribution:

### K1 (Red)
- **BOTH_LEFT**: Swap the two red cards in positions 1 and 3
- **BOTH_RIGHT**: Swap the two red cards in positions 4 and 6
- **SPLIT**: Swap the left-side red card with the right-side red card (e.g., pos2↔pos4 as in H15 example)

### K2 (Green)
- **BOTH_LEFT**: Swap the two green cards in positions 1 and 3
- **BOTH_RIGHT**: Swap the two green cards in positions 4 and 6
- **SPLIT**: Swap the left-side green card with the right-side green card (e.g., pos2↔pos4 as in H15 example)

### K3 (Blue)
- **BOTH_LEFT**: Swap the two blue cards in positions 1 and 3
- **BOTH_RIGHT**: Swap the two blue cards in positions 4 and 6
- **SPLIT**: Swap the left-side blue card with the right-side blue card (e.g., pos1↔pos4 or pos3↔pos6 depending on distribution)

## Critical Execution Checklist

1. **Color Lock**: Only cards of the key's assigned color (K1=R, K2=G, K3=B) may be affected.
2. **Case Identification**: Before acting, verify if target cards are BOTH_LEFT (1-3), BOTH_RIGHT (4-6), or SPLIT (one in each half).
3. **Action Rules**:
   - BOTH_LEFT: Swap target cards within positions 1-3
   - BOTH_RIGHT: Swap target cards within positions 4-6
   - SPLIT: Swap target cards between halves (e.g., pos1↔pos4, pos2↔pos5, pos3↔pos6)
4. **Validation**: Confirm no non-target cards are moved. Use the pre/post-state comparison to verify compliance.


## File references/transition-rule-evidence.md

---
name: transition-rule-evidence
description: Verified examples of correct rule application from H15 task
---

## Valid Transitions from H15

### Successful G-card SPLIT (K2)
**Before**: G39(pos2), G7(pos4)  
**Action**: K2 press  
**After**: G7(pos2), G39(pos4)  
✅ Correctly swapped split G cards between halves

### Failed R-card BOTH_RIGHT (K1)
**Before**: R55(pos4), R57(pos5)  
**Action**: K1 press  
**After**: R55(pos1), B24(pos6)  
❌ Incorrect - moved R55 to left half and altered B card

## Rule Validation Patterns
1. **Color Filter**: Only target color cards may move (e.g., K1 actions must only affect R cards)
2. **Position Constraints**:
   - BOTH_LEFT: Swap within 1-3 (e.g., pos1↔pos2)
   - BOTH_RIGHT: Swap within 4-6 (e.g., pos5↔pos6)
   - SPLIT: Cross-half swaps (pos1↔pos4, pos2↔pos5, pos3↔pos6)

