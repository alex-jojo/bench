---
name: r11-next-state
description: Predict the complete state after one action.
---

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Inspection Pair Verification
1. Confirm the inspection pair's track exists/absent in the before state (e.g., K1 → AB).
2. Only modify the track specified by the inspection pair; unrelated changes (e.g., removing CD when pressing K1) indicate errors.

### Toggle Mechanics
- Actions strictly toggle the inspection pair's track (e.g., K3 toggles BE): add if absent, remove if present.
- Repeated presses stabilize track presence (e.g., toggle K3 twice to ensure BE remains added).

### Track Management
- **Remove non-goal tracks**: Eliminate all tracks not in the goal state to simplify connectivity.
- **Prioritize goal tracks**: Use inspection pairs (K1: AB, K2: CD, K3: BE) to toggle critical tracks. Avoid redundant connections unless required.
- **Sequential simplification**: Remove tracks in stages (e.g., CE → AB → CD) to expose new connection opportunities.

### Iterative Adjustment
1. Apply button presses sequentially, evaluating post-action states after each press.
2. Refine actions based on feedback (e.g., add CD first, then remove CE, then add BE).

### Validation Checks
1. Verify only the expected track was modified (e.g., K2 = CD).
2. Confirm track presence/absence matches toggle logic.
3. Check inspection pair relationships (direct/indirect/disconnected) against goal requirements.
4. Monitor indirect routes created by toggling non-inspection-pair tracks (e.g., add CE to enable A → E → B).

### Critical Checks
- **Stop on goal achievement**: Halt further actions once the goal state is met to preserve budget.
- **Validate mapping accuracy**: Ensure actions target the exact track specified by the inspection pair (e.g., K3 → BE).
- **Track state logging**: Record presence/absence of all tracks after each action to ensure accurate subsequent modifications.

### Example
For K3 (BE): If BE is absent, add it; if present, remove it. Ensure AE/BD/DE remain unchanged unless required by the goal.
