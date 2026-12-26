

```markdown
# Track Map Button Interaction Skill

## Application Procedure

1. **Determine Pre-Press Relationship for Inspection Pair**:
   - **Direct**: If the track between the inspection pair (e.g., AB, CD, BE) exists in the initial state.
   - **Indirect**: If the track is absent but stations are connected via other tracks (e.g., C and D connected through A).
   - **Disconnected**: If the track is absent and no alternate route exists between the stations.

2. **Apply Button Press Effect**:
   - **Toggle the Track**: If the inspection pair's track is present, remove it; if absent, add it.
   - **Preserve Other Tracks**: Only the inspection pair's track is modified; all other tracks remain unchanged.

3. **Classify Post-Press Relationship**:
   - Re-evaluate connectivity based on the updated track configuration.

## Conditional Rules

### Rule 1: Track Presence Determines Direct Relationship
- **If** the inspection pair's track (e.g., AB, CD, BE) exists in the initial state:
  - **Relationship**: Direct.
  - **Effect**: Pressing the button removes the track.

### Rule 2: Indirect Relationship via Existing Tracks
- **If** the inspection pair's track is absent but stations are connected through other tracks (e.g., C and D via A):
  - **Relationship**: Indirect.
  - **Effect**: Pressing the button adds the track.

### Rule 3: Disconnected Relationship
- **If** the inspection pair's track is absent and no alternate route exists:
  - **Relationship**: Disconnected.
  - **Effect**: Pressing the button adds the track.

### Rule 4: Consistent Toggle Behavior
- **Always** toggle the inspection pair's track, regardless of the map state.
- **Example**: Pressing **K1 (AB)** toggles AB; pressing **K2 (CD)** toggles CD; pressing **K3 (BE)** toggles BE.

## Pre-Press Relationship Classification for Instance R06

Given the initial tracks `["AC", "AD", "BE", "CE"]`:

- **K1 (AB)**:
  - **Track AB**: Absent.
  - **Indirect Path**: No path exists between A and B (A is connected to C/D; B is connected to E; no shared connections).
  - **Relationship**: **Disconnected**.

- **K2 (CD)**:
  - **Track CD**: Absent.
  - **Indirect Path**: C is connected to A (AC), and D is connected to A (AD). Stations C and D are connected via A.
  - **Relationship**: **Indirect**.

- **K3 (BE)**:
  - **Track BE**: Present.
  - **Relationship**: **Direct**.

## Unresolved Cases

- **Trajectory Discrepancies**: Some steps in the trajectory (e.g., H01, H04) show edits affecting non-inspection pair tracks (e.g., AC, DE). These may indicate data inconsistencies or untested rules, but the problem statement asserts that the same button and relationship always select the same edit. Thus, the toggle rule is prioritized unless explicitly contradicted.

- **Indirect Path Detection**: The classification of indirect paths depends on the current track configuration, which may vary across states. For example, if AB is absent but AC and AE exist, stations A and B are indirectly connected via C and E (if AE and AC are present).

## Conclusion

The skill assumes that pressing a button toggles the inspection pair's track. Pre-press relationships are determined by the track's presence and connectivity. Discrepancies in the trajectory data are treated as potential errors or untested cases but do not invalidate the core toggle rule. The classification of relationships follows the presence of the track and the existence of indirect paths. This skill provides a deterministic framework for applying button presses and evaluating connectivity in the track map.
```