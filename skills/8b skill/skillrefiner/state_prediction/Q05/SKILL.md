q05-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key Rules
1. **BOTH_LEFT/RIGHT/SPLIT Determinism**: When both cards of the pressed key's color are in the same half (BOTH_LEFT/BOTH_RIGHT) or split (SPLIT), pressing the key rearranges them predictably. For BOTH_LEFT, move both cards to the left half in fixed order (leftmost to rightmost). For BOTH_RIGHT, leave unchanged. For SPLIT, swap cards between halves.
2. **Key-Specific Behavior**: K1 (B) moves left card to left half in BOTH_RIGHT; K2 (R) and K3 (G) swap split cards. No movement occurs if cards are already in target positions.
3. **Guardrails**: In SPLIT cases, only move one card at a time (prioritize leftmost). Avoid arbitrary movement directions for same key/case combinations.

### Cluster Conflicts
- Remove inconsistent rules (e.g., K1/B in SPLIT moving cards unpredictably). Replace with deterministic swaps.
- Qualify positive behaviors with conditions (e.g., 'BOTH_LEFT → fixed left-to-right order') to prevent over-application.