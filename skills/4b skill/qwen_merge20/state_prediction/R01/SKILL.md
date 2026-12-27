

# Skill: Button Press Effects Based on Inspection Pair Relationships

## Application Procedure

1. **Identify the inspection pair** (K1: AB, K2: CD, K3: BE) and determine its **pre-press relationship** (direct, indirect, or disconnected).
2. **Apply the corresponding edit** based on the relationship:
   - **Direct (track exists):** Remove the track of the inspection pair.
   - **Disconnected (track does not exist):** Add the track of the inspection pair.
   - **Indirect (connected via other tracks):** Remove a track in the path between the stations (e.g., DE for K3), though this is untested and may vary based on the current state.

## Conditional Rules

- **K1 (AB):**
  - **Direct:** Remove AB.
  - **Disconnected:** Add AB.
  - **Indirect:** Remove a track in the path (e.g., AE) if connected via other stations.

- **K2 (CD):**
  - **Direct:** Remove CD.
  - **Disconnected:** Add CD.
  - **Indirect:** Remove a track in the path (e.g., AC) if connected via other stations.

- **K3 (BE):**
  - **Direct:** Remove BE.
  - **Disconnected:** Add BE.
  - **Indirect:** Remove a track in the path (e.g., DE) if connected via other stations.

## Unresolved Cases

- **Indirect Relationships:** The action to remove a track in the path is untested and may vary based on the current state. For example, K3 (BE) might remove DE when indirectly connected, but this behavior is not consistently validated across all sources.
- **Disconnected Relationships:** While most sources agree to add the inspection pair's track, some (e.g., H03) suggest adding a track connected to one of the stations (e.g., AE for K1). However, the majority of evidence supports adding the direct track when disconnected.

## Evidence

- **Direct Relationships:** The majority of sources (H01, H03, H06, H08, H10, H13, H15, H17, H19) consistently support removing the inspection pair's track when it is present.
- **Disconnected Relationships:** The majority of sources (H01, H03, H04, H06, H08, H10, H13, H15, H17, H19) support adding the inspection pair's track when it is absent.
- **Indirect Relationships:** The action to remove a path track (e.g., DE for K3) is mentioned in H02 and H01 but is not consistently validated across all sources.

## Conclusion

The skill is validated for **direct** and **disconnected** relationships, with clear rules for removing or adding the inspection pair's track. **Indirect** relationships require further testing, as the action to remove a path track is untested and may vary based on the current state. The same button and relationship always select the same edit, but the exact track targeted may depend on the pre-press state.