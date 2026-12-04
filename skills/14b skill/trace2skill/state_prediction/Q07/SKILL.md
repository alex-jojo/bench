# Complete skill directory

## File SKILL.md

---
name: q07-next-state
description: Predict the complete state after one action.
---

## Transition rules

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-Specific Rearrangement Rules
Each key press applies distinct rules based on the inspected color and card positions (BOTH_LEFT, BOTH_RIGHT, SPLIT):
- **K1 (B - Blue)**:
  - **BOTH_LEFT**: Swap B cards within positions 1-3 (e.g., [B1, B2, X] → [B2, B1, X]).
  - **BOTH_RIGHT**: Swap B cards within positions 4-6.
  - **SPLIT**: Swap B cards across halves (e.g., B1 in 1 and B2 in 6 → B2 in 1 and B1 in 6). **Note**: May leave queue unchanged (H08 step 3) – verify before/after.
- **K2 (R - Red)**:
  - **BOTH_LEFT/RIGHT**: Reverse R cards within their half (e.g., [R1, R2, X] → [R2, R1, X]).
  - **SPLIT**: Swap R cards across halves (e.g., R1 in 2 and R2 in 5 → R2 in 2 and R1 in 5).
- **K3 (G - Green)**:
  - **BOTH_LEFT**: Move leftmost G to position 3 and rightmost to 1 (e.g., [G1, X, G2] → [G2, X, G1]).
  - **BOTH_RIGHT**: Move leftmost G in right half to 6 and rightmost to 4 (e.g., [X, X, G1, G2, X, X] → [X, X, G2, G1, X, X]).
  - **SPLIT**: Swap G cards across halves (e.g., G1 in 1 and G2 in 6 → G2 in 1 and G1 in 6). **Priority**: Press K3 for SPLIT to enable movement to target positions (e.g., positions 1/3).

### Validation Checkpoints
1. **Pre-Action Verification**: Identify both inspected color cards and their positions using inspection_colors. Apply rules strictly based on configuration (BOTH_LEFT/BOTH_RIGHT/SPLIT).
2. **Card Integrity Check**: Ensure only inspected color cards are rearranged; non-target cards remain unchanged.
3. **Rule Consistency**: Use predefined rules from [references/transition-rules.md](references/transition-rules.md). For example, K1 SPLIT may leave queue unchanged (H08) – always verify.

### Workflow Prioritization
1. **Color Grouping First**: Consolidate split cards into one half (e.g., K3 for G SPLIT) to enable deterministic rearrangement.
2. **Iterative Key Application**: Repeatedly apply the same key in varying configurations to incrementally align the queue (e.g., K1→K3→K2 sequence resolved H17).
3. **Sequential Key Order**: Prioritize K1 → K3 → K2 to resolve B → G → R cards systematically. Verify alignment after each step.

### Critical Failure Prevention
- **DO NOT** assume card positions – explicitly verify before/after each action.
- **DO NOT** modify queue size or introduce new cards. All transitions must preserve the original six distinct cards.
- **DO NOT** apply ad-hoc rules. Use only the predefined rules in references/transition-rules.md.


## File references/transition-rules.md

---
name: transition-rules
description: Detailed examples of key-specific rearrangement rules and validation checks
---

## Key-Specific Rearrangement Rules

### K1 (B - Blue)
- **BOTH_LEFT (positions 1-3)**: Swap the two B cards (e.g., [B1, B2, X] → [B2, B1, X]).
- **BOTH_RIGHT (positions 4-6)**: Swap the two B cards (e.g., [X, X, B1, B2, X, X] → [X, X, B2, B1, X, X]).
- **SPLIT**: Swap B cards across halves (e.g., B1 in 1 and B2 in 6 → B2 in 1 and B1 in 6). **Note**: May leave queue unchanged (H08 step 3) – verify before/after.

### K2 (R - Red)
- **BOTH_LEFT/RIGHT**: Reverse R cards within their half (e.g., [R1, R2, X] → [R2, R1, X]).
- **SPLIT**: Swap R cards across halves (e.g., R1 in 2 and R2 in 5 → R2 in 2 and R1 in 5).

### K3 (G - Green)
- **BOTH_LEFT**: Move leftmost G to position 3 and rightmost to 1 (e.g., [G1, X, G2] → [G2, X, G1]).
- **BOTH_RIGHT**: Move leftmost G in right half to 6 and rightmost to 4 (e.g., [X, X, G1, G2, X, X] → [X, X, G2, G1, X, X]).
- **SPLIT**: Swap G cards across halves (e.g., G1 in 1 and G2 in 6 → G2 in 1 and G1 in 6). **Priority**: Press K3 for SPLIT to enable movement to target positions (e.g., positions 1/3).

## Validation Examples
- **K1 SPLIT No-Op**: Observed in H08 step 3 – pressing K1 with split B cards may leave queue unchanged. Always verify.
- **K3 Priority**: In H01, pressing K3 for G SPLIT enabled movement to target positions, whereas pressing K1 mistakenly moved R cards.
- **K2 Consistency**: Correctly applied in H01 step 3 (R cards swapped across halves).

## Critical Constraints
- Only inspected color cards are rearranged; non-target cards remain unchanged.
- All transitions must preserve the original six distinct cards (no additions/removals).
- Use only predefined rules (no ad-hoc swaps).

