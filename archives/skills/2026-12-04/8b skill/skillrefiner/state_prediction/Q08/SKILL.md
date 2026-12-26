q08-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Validated Behaviors
1. **SPLIT Handling**: For SPLIT cases, apply explicit swaps: K1 (G) swaps 1↔4, K2 (R) swaps 2↔5, K3 (B) swaps 3↔6. These patterns are based on consistent observations across traces.
2. **BOTH_LEFT/BOTH_RIGHT Swaps**: When both cards are in the same half, swap their positions within that half (e.g., K1 swaps 1↔4 for BOTH_LEFT G cards). Verify this behavior occurs reliably before applying.
3. **BOTH_RIGHT to BOTH_LEFT**: K1 (G) in BOTH_RIGHT positions moves cards to BOTH_LEFT positions (as observed in Cluster 2). This requires confirming the target state alignment before execution.

### Restricted Assumptions
- Remove assumptions about deterministic movement for SPLIT cases (Cluster 101). Only apply swaps verified in multiple traces.
- Avoid rigid color-specific rotation rules (Cluster 102). Always check intermediate state progress toward the target configuration.

### Unresolved Cases
- BOTH_LEFT/BOTH_RIGHT transitions may produce inconsistent results (Cluster 100). Use these only when the target state is explicitly reachable via such swaps.