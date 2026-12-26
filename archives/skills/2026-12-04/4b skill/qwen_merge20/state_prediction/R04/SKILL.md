

```markdown
# Skill: Track Map Toggle Based on Inspection Pairs

## Application Procedure
1. **Identify the inspection pair** for the button press (K1: AB, K2: CD, K3: BE).
2. **Classify the pair before the press** as **direct**, **indirect**, or **disconnected** based on the current track map:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: The pair is connected via other stations (e.g., A-B-D for AB).
   - **Disconnected**: No route connects the pair.
3. **Toggle the track** between the pair:
   - If the pair is **direct**, the button **removes** the track (making it **disconnected**).
   - If the pair is **disconnected**, the button **adds** the track (making it **direct**).
   - If the pair is **indirect**, the button **adds** the track (making it **direct**).

## Conditional Rules
- **Button Action Consistency**: The same button and relationship always select the same edit (e.g., K3 (BE) toggles BE). However, anomalies in the trajectory (e.g., K3 adding DE instead of BE) may indicate data errors or non-standard behavior.
- **Track State Dependency**: The effect of a button press depends on the current state of the pair before the press:
  - **Direct → Remove Track**.
  - **Disconnected → Add Track**.
  - **Indirect → Add Track**.
- **Disconnection Classification**: A pair is **disconnected** if no direct or indirect route exists between them. If the pair is indirectly connected, pressing the button adds the direct track.

## Resolved Cases
- **K1 (AB)**:
  - If AB is **disconnected**, pressing K1 adds AB (direct).
  - If AB is **direct**, pressing K1 removes AB (disconnected).
- **K2 (CD)**:
  - If CD is **disconnected**, pressing K2 adds CD (direct).
  - If CD is **direct**, pressing K2 removes CD (disconnected).
- **K3 (BE)**:
  - If BE is **direct**, pressing K3 removes BE (disconnected).
  - If BE is **disconnected**, pressing K3 adds BE (direct).
  - If BE is **indirect**, pressing K3 adds BE (direct).

## Unresolved Cases
- **Anomalies in Trajectory**: Some steps show the button adding tracks not in the inspection pair (e.g., K3 adding DE instead of BE). These may indicate:
  - **Data errors** in the trajectory.
  - **Non-standard behavior** where the button affects unrelated tracks.
  - **Edge cases** where the button's effect depends on the map's state beyond the inspection pair.
- **Indirect Classification**: If a pair is indirectly connected but the track is already present, the button may **remove** it, leading to inconsistencies.

## Evidence from Trajectories
- **K3 (BE)**: In some steps, pressing K3 adds DE instead of BE, contradicting the inspection pair. This suggests the button may have side effects or the trajectory contains errors.
- **K1 (AB)**: In some steps, pressing K1 adds CE instead of AB, indicating potential inconsistencies in the button's effect.

## Conclusion
The button press toggles the track between the assigned pair based on its current state (direct, indirect, or disconnected). However, anomalies in the trajectory may indicate data errors or non-standard behavior. The same button and relationship always select the same edit, but exceptions exist that require further investigation.
```