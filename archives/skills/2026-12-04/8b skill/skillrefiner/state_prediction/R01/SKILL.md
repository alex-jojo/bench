name: r01-next-state
description: Predict the complete state after one action.

## Transition rules

1. **Track Toggle Rule**: Pressing a button toggles the direct track for its assigned inspection pair (e.g., K1 toggles AB), maintaining all other tracks unchanged. This ensures buttons only modify their explicitly defined pair.
2. **Classification Rule**: Classify station pairs as:
   - `direct`: Track exists between them
   - `indirect`: Connected via other tracks but no direct link
   - `disconnected`: No path exists
   This classification is determined strictly by the pre-action track state.
3. **Connectivity Resolution**: Button presses may create/destroy direct connections, which can alter indirect connections but never introduce new tracks outside the inspection pair.

