---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color Position Rules
- **BOTH_LEFT**: Move both cards to right half (positions 4-6) while preserving original order
- **BOTH_RIGHT**: Move both cards to left half (positions 1-3) while preserving original order
- **SPLIT**: Move left card to position 1, right card to position 6 (maintaining relative order)

### Key-Specific Behavior
- **K1 (Blue)**: In SPLIT cases, left B card moves to 1; in BOTH_LEFT, preserves relative order
- **K2 (Green)**: In SPLIT cases, left G card moves to 1; in BOTH_LEFT, moves to positions 4-6
- **K3 (Red)**: In BOTH_LEFT cases, preserves relative order of R cards

### Inspection Key Effects
- **Both-left cards**: Press key to shift both to front (positions 1-3)
- **Split cards**: Press key to consolidate both to left half (positions 1-3)
- **Both-right cards**: Press key to split into left/right halves

### Transition Strategies
1. **Priority Order**: Address split-color cases first, process in K1 (B) → K2 (G) → K3 (R) order
2. **Split Handling**: Move split cards to left half (positions 1-3) using corresponding key
3. **Iterative Adjustments**: Apply same key up to 3 times for fine-tuning positions
4. **Target Alignment**: Verify card positions against target sequence after each action
5. **Budget Efficiency**: Prioritize actions that directly reduce distance to target configuration

### Validation
Always confirm: K1=Blue, K2=Green, K3=Red. Verify color distribution and card positions post-press before considering action successful.
