

### Skill: Button Press Effects Based on Inspection Pair Relationship

**Rules:**
1. **K1 (AB):**
   - **Direct (AB exists):** Remove AB.
   - **Disconnected (AB does not exist):** Add AB.
   - **Indirect (AB not directly connected but reachable via other stations):** No change.

2. **K2 (CD):**
   - **Direct (CD exists):** Remove CD.
   - **Disconnected (CD does not exist):** Add CD.
   - **Indirect:** No change.

3. **K3 (BE):**
   - **Direct (BE exists):** Remove BE.
   - **Disconnected (BE does not exist):** Add BE.
   - **Indirect:** No change.

**Exceptions and Notes:**
- **H02, H03, H08:** Some trajectories show inconsistencies, such as adding CE instead of BE when BE is disconnected. This suggests the rule might not always strictly apply the inspection pair's track, but the majority of cases support the above rules.
- **H09, H19:** Confirm K3 adds BE when disconnected.
- **H01, H03, H05:** Confirm K1 and K2 follow the direct/disconnected toggle rule.

**Unresolved Cases:**
- Trajectories where the inspection pair is indirect (e.g., BE connected via other stations) do not appear in the data, so the effect of K3 in such cases is unknown.
- Cases where the inspection pair is disconnected but a different track is added (e.g., CE instead of BE) may involve additional, unstated rules or errors in the provided data.