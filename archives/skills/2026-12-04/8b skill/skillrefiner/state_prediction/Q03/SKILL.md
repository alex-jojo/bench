q03-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Color-based movement rules
- **SPLIT cases**: Pressing a key moves the left card to position 1 *only if it's not already there*; the right card moves to the next available position in the right half (positions 4-6). This applies to K1 (G) moving to position 3, K2 (R) to position 1, and K3 (B) leftward by one position.
- **BOTH_LEFT/BOTH_RIGHT**: Move one card to the opposite half, prioritizing K3 (B) in BOTH_LEFT and K2 (R) in BOTH_RIGHT to avoid inconsistent patterns.
- **Guardrails**: Do not press K2 (R) or K3 (B) in BOTH_RIGHT scenarios; avoid pressing K1 (G) or K2 (R) in SPLIT cases unless the left card is confirmed to move to front.

### State transition logic
When both cards of the pressed color are in the same half (BOTH_LEFT/BOTH_RIGHT), move one card to the opposite half. For SPLIT cases, prioritize left-card repositioning to the front (position 1) and right-card repositioning to the right half.