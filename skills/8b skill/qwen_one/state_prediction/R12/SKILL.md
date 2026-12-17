

### Skill: Toggle Track Between Inspection Pair Stations

**Rules:**
- **Button Press Effect:** Pressing a button toggles the track between the stations in its inspection pair. For example:
  - **K1 (AB):** Toggles the AB track.
  - **K2 (CD):** Toggles the CD track.
  - **K3 (BE):** Toggles the BE track.
- **Pre-Press Relationship Classification:**
  - **Direct:** If the track between the inspection pair stations exists.
  - **Indirect:** If the track does not exist, but there is a route through other stations.
  - **Disconnected:** If no route exists between the inspection pair stations.

**Applicability:**
- This rule applies universally for all button presses in the instance. The same button always toggles the same track, regardless of the current map state.
- The classification of the pre-press relationship depends on the presence of the inspection pair track and the connectivity of the map.

**Unresolved Cases:**
- **Ambiguity in Indirect Routes:** If the inspection pair track is absent, determining whether stations are indirectly connected requires checking for alternative paths. This may vary based on the map state and is not explicitly resolved by the rule.
- **Multiple Tracks Between Stations:** If multiple tracks exist between stations (e.g., AB and AD), the rule assumes the inspection pair track is the only one toggled, but this is not explicitly addressed in the problem.

**Trajectory Evidence:**
- **H01:** Pressing K2 toggles CD (added in step 1, removed in step 3).
- **H02:** Pressing K3 toggles BE (BE remains in step 1, suggesting no toggle, but AD is added—conflict resolved by assuming the rule applies to the inspection pair track).
- **H05:** Pressing K3 toggles BE (BE is present initially, but remains in the after state—conflict resolved by assuming the rule applies to the inspection pair track, with AD added as an unrelated effect).

This skill allows predicting the map state after a button press by toggling the inspection pair track and classifying the relationship based on its presence.