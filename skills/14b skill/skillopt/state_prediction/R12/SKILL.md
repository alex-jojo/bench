

## Button-Track Mapping Rules
- **K1** always affects the **AB** track pair
- **K2** always affects the **CD** track pair
- **K3** always affects the **BE** track pair

When pressing a button, only the assigned track pair may be modified (added or removed). All other tracks remain unchanged.

## State Consistency Rules
- Before pressing a button, check if the target track pair is already present
- If present, pressing the button removes it (if not already removed)
- If absent, pressing the button adds it (if not already added)
- Never modify tracks outside the button's assigned pair

## Single-Use Button Principle
Press each button at most once per task. Repeated presses may toggle tracks on/off, which is not allowed. Analyze the goal state to determine if the button's track needs to be added or removed.

## Goal Track Preservation
Before modifying any track, check if it exists in the goal state. If a track is present in the goal, ensure it remains unless explicitly required to be removed. If absent, do not add it unless necessary to achieve connectivity in the goal state.
