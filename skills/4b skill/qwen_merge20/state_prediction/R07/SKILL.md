

```markdown
# Skill: Track Map Classification and Button Press Effects

## Application Procedure

1. **Identify the inspection pair** for the button press (K1: AB, K2: CD, K3: BE).
2. **Classify the pair before the press** as **direct**, **indirect**, or **disconnected** based on the current track map:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: The pair is connected via other stations (e.g., BE is connected via D).
   - **Disconnected**: No route connects the pair.
3. **Press the button** to toggle the track between the pair:
   - If the track exists, it is removed.
   - If the track does not exist, it is added.
4. **Update the track map** to reflect the new state after the press.

## Conditional Rules

### 1. Classification of the Pair Before the Press
- **Direct**: If the pair has a direct track (e.g., AB exists).
- **Indirect**: If the pair is connected via other stations (e.g., BE is connected via D).
- **Disconnected**: If no direct or indirect track exists between the pair.

### 2. Button Press Effects
- **K1 (AB)**: Toggles the track between A and B.
  - If AB is present, it is removed.
  - If AB is absent, it is added.
- **K2 (CD)**: Toggles the track between C and D.
  - If CD is present, it is removed.
  - If CD is absent, it is added.
- **K3 (BE)**: Toggles the track between B and E.
  - If BE is present, it is removed.
  - If BE is absent, it is added.

### 3. Context-Dependent Effects
- The same button may have different effects based on the current state of the track map.
- For example, pressing K3 (BE) may add BE if it is disconnected, or add DE if the map state requires it (though this is inconsistent with the inspection pair).

### 4. Resolved Cases
- **K3 (BE)**: If B and E are disconnected, pressing K3 adds BE (direct). If connected via D (indirect), pressing K3 adds BE (making it direct).
- **K2 (CD)**: If CD is present, pressing K2 removes it. If CD is absent, pressing K2 adds it.
- **K1 (AB)**: If AB is present, pressing K1 removes it. If AB is absent, pressing K1 adds it.

### 5. Unresolved Cases
- **K1 (AB)**: In some steps, pressing K1 adds tracks like AC or BD, which are not part of the inspection pair. This suggests the button may have additional effects not tied to the inspection pair, though this is unconfirmed.
- **K3 (BE)**: In some steps, pressing K3 adds DE instead of BE. This may indicate an error in the trajectory data or an untested rule where the button affects non-pair tracks.

## Example: Pressing K3 (BE)
- **Before Press**: B and E are disconnected (no direct or indirect track).
- **After Press**: B and E are connected via BE (direct).
- **Track Map**: BE is added.

## Conclusion
The button press toggles the track between the inspection pair's stations. The classification of the pair before the press determines the effect (add/remove). The same button and relationship always select the same edit, but the effect may vary based on the current state of the track map. Unresolved cases include potential inconsistencies in the trajectory data or untested rules where the button affects non-pair tracks.
```