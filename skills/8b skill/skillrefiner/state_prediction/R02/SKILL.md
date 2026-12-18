---
name: r02-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button effects
For each button press, toggle the track between the inspection pair's stations:
- **K1 (AB)**: Add AB if pre-press relationship is indirect/disconnected; remove AB if direct.
- **K2 (CD)**: Add CD if pre-press relationship is indirect/disconnected; remove CD if direct.
- **K3 (BE)**: Add BE if pre-press relationship is indirect/disconnected; remove BE if direct.

## Relationship classification
Before pressing a button, determine the relationship between the inspection pair:
1. **Direct**: A direct track exists between the stations.
2. **Indirect**: No direct track, but connected via other stations.
3. **Disconnected**: No route connects the stations (no direct or indirect path).

## Edge cases
- If the button affects non-inspection pair tracks (e.g., K3 adding DE in R02/H16), this is unresolved and may indicate data inconsistency.
- Conflicts like K1 removing CE instead of AB (R02/H19) are exceptions but do not override the core toggle rule.

## Key observations
- **Supported by R02/H15, H18, H02**: K1 toggles AB based on pre-press state.
- **Supported by R02/H10, H13**: K2 toggles CD based on indirect/disconnected state.
- **Supported by R02/H11, H15**: K3 toggles BE based on pre-press state.
- **Unresolved conflicts**: R02/H16 (K3 adds DE), R02/H19 (K1 removes CE) suggest potential data errors or unaccounted rules.
