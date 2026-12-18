---
name: r06-next-state
description: Predict the complete state after one action.
---
# Transition rules

## Button toggle logic
Each button toggles the track corresponding to its inspection pair:
- **K1 (AB)**: Toggles the AB track. If AB is absent (disconnected or indirect), it is added. If present (direct), it is removed.
- **K2 (CD)**: Toggles the CD track. If CD is absent (disconnected or indirect), it is added. If present (direct), it is removed.
- **K3 (BE)**: Toggles the BE track. If BE is absent (disconnected or indirect), it is added. If present (direct), it is removed.

## Pre-press relationship determination
The relationship between the inspection pair stations is classified as:
1. **Direct**: A direct track exists between them.
2. **Indirect**: Connected through other stations (e.g., A-B via C-D-E).
3. **Disconnected**: No path exists between them.

## Simultaneous changes
Other tracks remain unchanged unless explicitly modified by the button's action. For example, pressing K1 (AB) only affects AB; other tracks like CD or BE are unaffected unless the button's action indirectly alters them (e.g., through chain reactions). However, such indirect effects are considered exceptions and not part of the core toggle logic.

## Resolved conflicts
- **K1 toggles AB**: Confirmed in R06/H07 (disconnected→direct), R06/H09 (direct→disconnected), and R06/H16 (absent→added).
- **K2 toggles CD**: Confirmed in R06/H09 (disconnected→direct), R06/H10 (direct→removed), and R06/H16 (present→removed).
- **K3 toggles BE**: Confirmed in R06/H09 (direct→disconnected), R06/H10 (disconnected→direct), and R06/H16 (absent→added).

## Unresolved cases
- **K2's inconsistent effects**: R06/H17 shows K2 adding DE instead of CD, suggesting potential exceptions or data inconsistencies. These are marked as unresolved and should not override the core toggle rule.

## Example application
If before pressing K2, CD is present (direct), pressing K2 removes CD. If CD is absent (disconnected), pressing K2 adds CD. Indirect relationships (e.g., C connected to D via A) trigger addition of CD.

