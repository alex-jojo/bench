---
name: state-prediction-q11-h17
description: |
  Skill: Color-Based Rearrangement Rules for Key Presses using color-position-swap
---

### Skill: Color-Based Rearrangement Rules for Key Presses

**Supported Rules:**
- **K1 (Red):**
  - *BOTH_LEFT (cards in positions 1-3):* [reuse skill: color-position-swap | when: BOTH_LEFT | provides: move both cards to right half]
  - *BOTH_RIGHT (cards in positions 4-6):* [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: move both cards to left half]
  - *SPLIT (one card in each half):* [reuse skill: color-position-swap | when: SPLIT | provides: move right-half card to left half]

- **K2 (Green):**
  - *BOTH_LEFT (cards in positions 1-3):* [reuse skill: color-position-swap | when: BOTH_LEFT | provides: move both cards to right half]
  - *SPLIT (one card in each half):* [reuse skill: color-position-swap | when: SPLIT | provides: move right-half card to left half]

- **K3 (Blue):**
  - *SPLIT (one card in each half):* [reuse skill: color-position-swap | when: SPLIT | provides: move right-half card to left half]
  - *BOTH_RIGHT (cards in positions 4-6):* [reuse skill: color-position-swap | when: BOTH_RIGHT | provides: move both cards to left half]

**Unresolved Cases:**
- **K3 (Blue) in SPLIT:** Step 6 shows a different behavior (both B cards moved to the right), suggesting potential variability or untested rules for this key and case.
- **K1 (Red) in SPLIT:** Step 5 (no change) and other configurations may require further observation.

**Evidence:**
- Trajectory H17 (steps 1–7) confirms the rules for K1, K2, and K3 in specific cases. The terminal reward (1) validates that the sequence of actions achieves the goal within the budget. However, untested scenarios (e.g., K3 in SPLIT with different positions) remain unresolved.
