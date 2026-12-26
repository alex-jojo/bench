

## Button-Track Mapping Rules

Each button press must target the inspection pair defined in `inspection_pairs`:
- **K1** always affects **AB**
- **K2** always affects **CD**
- **K3** always affects **BE**

## Edit Decision Rules

For the target track of the pressed button:
1. If the track is **present** in the current state (direct relationship), **remove** it.
2. If the track is **absent** (indirect or disconnected), **add** it.

This applies regardless of other tracks on the map.

**Rule 4: Relationship Classification**
- Direct: inspection pair track exists
- Indirect: inspection pair track does not exist but stations are connected via other tracks
- Disconnected: no path connects the inspection pair stations

### State Transition Logic
1. Evaluate the pre-press relationship (direct, indirect, disconnected) for the inspection pair of the pressed button.
2. Apply the corresponding operation (remove/add) to the target track as defined in the button rules.
3. All other tracks remain unchanged.

**Rule 1: Button K1 (AB) Edits**
- If AB is present (direct relationship): remove AB
- If AB is absent (indirect or disconnected): add AB
