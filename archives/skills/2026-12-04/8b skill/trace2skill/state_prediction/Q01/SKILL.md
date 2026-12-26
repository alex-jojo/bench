# Complete skill directory

## File SKILL.md

---
name: q01-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Configuration-Specific Actions
- **BOTH_LEFT**: Swap cards within left half (1-3), preserving relative order.
- **BOTH_RIGHT**: Swap cards within right half (4-6), maintaining original sequence.
- **SPLIT**: Move left card to left half end (position 3) and right card to right half start (position 4). Apply to all colors (R/B/G).

### Key-Specific Rules
- **K1 (R)**: Prioritize same-half swaps; resolve splits by aligning right card to positions 1-3.
- **K2 (B)**: Swap cards in same halves; move left card to position 1 in splits.
- **K3 (G)**: Move right card to right half (4-6) in splits; use for critical card alignment (e.g., G9).

### Positional Checks
1. Identify BOTH_LEFT/BOTH_RIGHT/SPLIT before pressing keys.
2. Avoid redundant swaps; plan moves toward target positions.

### Validation Steps
1. Verify intermediate states for essential cards (e.g., R cards in positions 2-3).
2. Place fixed-position cards (e.g., B12 to position 1) early to prevent conflicts.

### Prioritization
1. Resolve SPLIT cases first to minimize steps.
2. Process colors in R → G → B sequence for systematic alignment.

**Note**: Always use K1=Red, K2=Blue, K3=Green per inspection_colors mapping.

- [transition-rule-evidence](references/transition-rule-evidence.md)


## File references/transition-rule-evidence.md

---
title: Transition Rule Evidence
---

### Split-Color Priority
- **K3 (G)**: In splits, move right card to positions 4-6 (e.g., resolved H18 failure).
- **K1 (R)**: Align both cards to left half (positions 1-3) in splits.

### Same-Half Swaps
- **BOTH_LEFT/BOTH_RIGHT**: Press key to swap card order for precise control (e.g., R9 to position 2).

### Sequential Color Order
- **R → G → B**: Reduces complexity by gradually aligning the queue with targets.
- Example: K1 (R) pressed twice in steps 2–3 resolved recurring R card issues.

