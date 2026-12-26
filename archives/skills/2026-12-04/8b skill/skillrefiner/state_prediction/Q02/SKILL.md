q02-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Validated Behaviors
1. **BOTH_RIGHT**: Pressing a key moves the leftmost card of its color to the left half (positions 1-3) for K1 (B), K2 (G), and K3 (R). If both cards are in the right half, this initiates reordering.
2. **SPLIT**: Pressing a key moves the right card of its color to the right half (positions 4-6) for K1 (B), K2 (G), and K3 (R). This prioritizes aligning cards toward the goal.
3. **BOTH_LEFT**: Pressing a key swaps adjacent cards within the left half (positions 1-3) for K1 (B) and K2 (G). For K3 (R), this configuration is invalid (guardrail: never press K3 when both cards are in the left half).

### Guardrails
- **Split Position Guardrail**: Do not press a key if the two cards of its color are in split positions (one in left, one in right half).
- **Target Color Verification**: Only move cards of the key's assigned color. Unintended swaps of non-target colors are prohibited.

### Unresolved Effects
- K2 (G) and K3 (R) behavior in BOTH_LEFT configurations requires further validation.

