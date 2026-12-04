When pressing a key, apply deterministic rules based on the spatial configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT) of its inspected color's cards:
- K1 (B): SPLIT → move rightmost B to position 1 and leftmost B to position 3; BOTH_RIGHT → move B cards to positions 3-4
- K2 (G): SPLIT → move rightmost G to position 3; BOTH_LEFT → shift left-side G to position 6
- K3 (R): SPLIT → swap positions 4 and 6; BOTH_RIGHT → complex swaps within positions 1-4

Guardrail: For split configurations, always prioritize moving the rightmost card of the inspected color to position 6 (if in right half) or position 3 (if in left half) when pressing a key.