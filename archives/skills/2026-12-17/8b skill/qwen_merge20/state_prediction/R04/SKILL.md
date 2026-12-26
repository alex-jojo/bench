

# Skill: Button Press Toggle Rules for Track Relationships

## **Application Procedure**  
1. **Identify the button pressed** (K1, K2, or K3) and its inspection pair (AB, CD, or BE).  
2. **Determine the pre-press relationship** between the inspection pair stations:  
   - **Direct**: The inspection pair track (AB, CD, or BE) exists.  
   - **Disconnected**: The inspection pair track is absent, and no other path connects the stations.  
   - **Indirect**: The inspection pair track is absent, but other tracks form a path between the stations.  
3. **Apply the toggle action**:  
   - If the inspection pair track is absent (disconnected or indirect), add it (direct).  
   - If the inspection pair track is present (direct), remove it (disconnected).  
4. **Output the post-press relationship** based on the updated track state.  

---

## **Conditional Rules**  
| Button | Inspection Pair | Target Track | Pre-Press Relationship | Post-Press Relationship |  
|--------|------------------|--------------|-------------------------|--------------------------|  
| **K1** | AB               | AB           | Direct (AB exists)      | Disconnected (AB removed)|  
| **K1** | AB               | AB           | Disconnected (AB absent)| Direct (AB added)        |  
| **K1** | AB               | AB           | Indirect (AB absent, but path exists)| Direct (AB added)|  
| **K2** | CD               | CD           | Direct (CD exists)      | Disconnected (CD removed)|  
| **K2** | CD               | CD           | Disconnected (CD absent)| Direct (CD added)        |  
| **K2** | CD               | CD           | Indirect (CD absent, but path exists)| Direct (CD added)|  
| **K3** | BE               | BE           | Direct (BE exists)      | Disconnected (BE removed)|  
| **K3** | BE               | BE           | Disconnected (BE absent)| Direct (BE added)        |  
| **K3** | BE               | BE           | Indirect (BE absent, but path exists)| Direct (BE added)|  

**Key Assumptions**:  
- The toggle action always targets the inspection pair track (AB, CD, or BE).  
- The pre-press relationship is determined by the presence of the inspection pair track and existing connectivity.  
- Indirect relationships are only valid if the inspection pair track is absent but other tracks provide a path.  

---

## **Unresolved Cases**  
1. **Non-Inspection Pair Edits**:  
   - Trajectory data shows buttons affecting tracks not in their inspection pair (e.g., K1 toggling CE, K3 toggling DE).  
   - **Resolution**: These discrepancies may stem from trajectory errors or untested rules. The skill assumes the inspection pair track is the sole target unless explicitly contradicted.  

2. **Indirect Path Ambiguity**:  
   - Classifying indirect relationships requires analyzing the full track set.  
   - **Resolution**: If the inspection pair track is absent and no path exists, the relationship is disconnected. If a path exists, it is indirect.  

3. **Button Behavior Variability**:  
   - Some trajectories show inconsistent outcomes (e.g., K1 removing AB but leaving other tracks unchanged).  
   - **Resolution**: The skill assumes the toggle rule is deterministic for the inspection pair track, with other edits considered anomalies.  

---

## **Example Workflow**  
**Scenario**: Press K3 (BE) when BE is absent and no path exists between B and E.  
1. **Pre-Press**: BE is absent → **Disconnected**.  
2. **Action**: Add BE (direct).  
3. **Post-Press**: BE exists → **Direct**.  

**Scenario**: Press K1 (AB) when AB exists and A and B are connected via C.  
1. **Pre-Press**: AB exists → **Direct**.  
2. **Action**: Remove AB.  
3. **Post-Press**: AB is absent, but A and B are connected via C → **Indirect**.  

---

## **Notes**  
- This skill assumes the inspection pair track is the only target for toggling.  
- Unresolved cases involving non-Inspection Pair edits are treated as potential errors or untested rules.  
- The skill is validated by majority of trajectory data but requires further evidence for edge cases.