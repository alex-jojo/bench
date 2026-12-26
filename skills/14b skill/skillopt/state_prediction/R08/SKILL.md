

## Rule: K1 Edit Behavior
**Condition**: Inspection pair AB's relationship before press
- Disconnected (AB not present and no direct path): Add CE (if CE not present), else Add AB
- Direct (AB exists): Remove BD

## Rule: K2 Edit Behavior
**Condition**: Inspection pair CD's relationship before press
- Direct (CD exists): Remove CD
- Indirect (CD not present but C/D connected): Add CD
- Disconnected (CD not present and C/D not connected): Add DE

## Rule: K3 Edit Behavior
**Condition**: Inspection pair BE's relationship before press
- Direct (BE exists): Remove BE and Add CD
- Disconnected (BE not present and no indirect connection): Add BE

## State Transition Constraints
1. Track presence is undirected (AB = BA)
2. Relationship classification depends on direct track existence and connectivity through other stations
3. Edits target any track, not necessarily the inspection pair
