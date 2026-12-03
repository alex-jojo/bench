q04-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Validated behaviors:
1. **BOTH_LEFT → BOTH_RIGHT**: Pressing K1 (R) swaps both R cards in the left half (BOTH_LEFT) to the right half (BOTH_RIGHT) when no other colors occupy the left half.
2. **BOTH_RIGHT → BOTH_LEFT**: Pressing K3 (B) swaps both B cards in the right half (BOTH_RIGHT) to the left half (BOTH_LEFT) when no other colors occupy the right half.
3. **SPLIT → LEFT_ONLY**: Pressing K2 (G) moves the right G card (in SPLIT) to the left half, leaving the left G card in place, when no other colors occupy the left half.
4. **BOTH_LEFT → SPLIT**: Pressing K2 (G) moves one G card from the left half (BOTH_LEFT) to the right half, creating a SPLIT configuration, when no other colors occupy the right half.

### Guardrails:
- **Avoid split positions**: Do not press keys when cards are in SPLIT configuration (one in each half) due to inconsistent rearrangement patterns.
- **No cross-color swaps**: Only rearrange BOTH_LEFT/BOTH_RIGHT cards if the color's cards are the only ones in that half.

### Unresolved effects:
- The exact behavior of K1 (R) in BOTH_RIGHT configurations remains ambiguous without additional state context.