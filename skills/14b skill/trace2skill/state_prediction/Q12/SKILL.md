# Complete skill directory

## File SKILL.md

---
name: q12-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Specific Color Rules

Each key action affects **only** cards of its assigned color:
- **K1 (B)**: Only blue cards (BXX) may move
- **K2 (G)**: Only green cards (GXX) may move
- **K3 (R)**: Only red cards (RXX) may move

### Position-Based Rearrangement Rules

**BOTH_LEFT** (both target cards in positions 1-3):
- Move both cards to the front in original order (e.g., positions 2+3 → new positions 1+2)

**BOTH_RIGHT** (both in positions 4-6):
- **No effect** (avoid to conserve budget)

**SPLIT** (one in each half):
- Move left card to position 1
- Move right card to position 6
- Example: K1 (B) with B cards in positions 3+5 → B26→1, B85→6

### Key-Specific Rearrangement Examples

- **K1 (B) - SPLIT**: Swap split cards across halves (e.g., B11 (pos3) and B19 (pos4) → B19→3, B11→4)
- **K2 (G) - SPLIT**: Swap split cards across halves (e.g., G50 (pos3), G2 (pos5) → G50→6, G2→3)
- **K3 (R) - SPLIT**: Rotate positions 3-4-5 (e.g., R44 (pos2), R18 (pos3) → R18→1, R44→3)

### Configuration-Specific Rules

- **BOTH_LEFT**: Pressing the key swaps the first card of the left half (positions 1-2) or performs localized swaps within the left half (e.g., K2 swaps positions 1-2 when G cards are in 2-3).
- **BOTH_RIGHT**: Pressing the key has **no effect** (avoid to conserve budget).
- **SPLIT**: Pressing the key moves the right-side card to position 1 (K3's effect on R cards in 4 and 6) or swaps non-target cards across halves (e.g., K1's effect on split B cards).

### Validation & Constraints

- **Color Verification**: Before action, confirm the target color matches the key’s inspection color (K1: B, K2: G, K3: R)
- **Consistency**: Same key+case must use identical rearrangement rules across all steps
- **Position Tracking**: Track card positions across steps to avoid disrupting stabilized positions
- **Cross-Color Check**: After action, ensure only target color cards moved (e.g., K1 only affects B cards)
- **Split Case Check**: Confirm split cases result in cross-half swaps (e.g., positions 2↔5, 3↔4)

### Iterative Alignment
Repeated key presses can systematically shift cards toward target positions. For example, pressing K2 thrice may progressively move G cards forward.

### Goal Preservation
Once a target state is achieved (e.g., G33 in position 1), avoid pressing keys that could displace it unless necessary. Validate post-action states against transition examples in [references/transition-rules.md](references/transition-rules.md).

See [references/transition-rules.md](references/transition-rules.md) for detailed case examples and validation checkpoints.


## File references/transition-rules.md

---
name: transition-rules
description: Detailed transition examples for key-color cases
---

## Transition Rule Evidence

### K2 (G) - BOTH_RIGHT
**Before**: G33 (pos 4), G4 (pos 5)  
**After**: G33 (pos 1), G4 (pos 5)  
*Observed in step 3 of H08.md*

### K1 (B) - SPLIT
**Before**: B61 (pos 3), B59 (pos 4)  
**After**: B59 (pos 3), B61 (pos 5)  
*Observed in step 5 of H08.md*

### K3 (R) - SPLIT
**Before**: R41 (pos 1), R29 (pos 4)  
**After**: R29 (pos 1), R41 (pos 4)  
*Observed in step 1 of H08.md*

## Validation Checkpoints
- After moving G33 to front, verify no subsequent K1 or K3 presses until goal is confirmed.
- For SPLIT cases, ensure card positions are swapped, not moved to end.
- K3 SPLIT must consolidate into left half (positions 1-2).

