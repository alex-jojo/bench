---
name: r04-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Key-Track Mapping
- Each key (K1:AB, K2:CD, K3:BE) strictly modifies only its inspection pair track. Actions must add/remove the track in the key's pair, not others (e.g., K3 affects BE, not DE or CE).

### Pre-Action Verification
- Verify track presence in current state: add if absent, remove if present.
- Confirm action aligns with inspection pair definition (e.g., K1:AB must modify AB only).

### Goal Alignment
- Prioritize tracks directly contributing to the goal (e.g., AC, CE, DE). Remove redundancies (e.g., BE, AB) blocking progress.
- Maintain indirect paths when removing direct tracks to preserve connectivity.

### Validation Check
After each action: 1. Confirm track existence 2. Verify action effect matches inspection pair 3. Ensure connectivity (direct/indirect/disconnected) for all pairs 4. Validate alignment with goal state.

### Sequential Press Strategy
Press keys in order that prioritizes adding required tracks first (e.g., K1 before K2) to avoid interference.
