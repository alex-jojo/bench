

# Track Map Edit Skill for Button Actions (R11)

## Application Procedure
1. **Identify the button** (K1, K2, K3) and its inspection pair (AB, CD, BE).
2. **Determine the pre-press relationship** between the inspection pair's stations:
   - **Direct**: Track exists.
   - **Indirect**: No direct track, but stations are connected via other tracks.
   - **Disconnected**: No path exists between stations.
3. **Apply the toggle rule** for the inspection pair's track (add if absent, remove if present).
4. **Check for unresolved cases** where the button affects non-inspection-pair tracks (e.g., K3 may add AE instead of BE).

---

## Conditional Rules

| Button | Pre-Press Relationship | Action | Target Track | Notes |
|--------|------------------------|--------|--------------|-------|
| **K1 (AB)** | Direct (AB exists) | Remove | AB | Consistent across H01, H03, H06 |
| **K1 (AB)** | Indirect (AB absent but connected via other tracks) | Remove | AB | Observed in H03 (step 4) |
| **K1 (AB)** | Disconnected (AB absent and no indirect path) | Add | AB | Observed in H03 (step 1) |
| **K2 (CD)** | Direct (CD exists) | Remove | CD | Consistent in H02, H05, H06 |
| **K2 (CD)** | Indirect (CD absent but connected via other tracks) | Remove | CD | Observed in H03 (step 2) |
| **K2 (CD)** | Disconnected (CD absent and no indirect path) | Add | CD | Observed in H03 (step 2) |
| **K3 (BE)** | Direct (BE exists) | Remove | BE | Consistent in H03, H06, H09 |
| **K3 (BE)** | Indirect (BE absent but connected via other tracks) | Remove | BE | Observed in H03 (step 3) |
| **K3 (BE)** | Disconnected (BE absent and no indirect path) | Add | BE | Consistent in H03, H06, H09 |

---

## Relationship Classification Logic
- **Direct**: Track exists explicitly (e.g., AB, CD, BE).
- **Indirect**: Stations are connected via other tracks (e.g., A-B via A-D-C-B).
- **Disconnected**: No route exists (e.g., BE absent and no indirect path).

**Example**:  
- If AB is absent but A is connected to D and D to B, the relationship between A and B is **indirect**.

---

## Unresolved Cases
1. **K2 (CD)**:  
   - In H02, pressing K2 removes AD (not CD), suggesting indirect effects.  
   - In H04, pressing K2 adds DE (not CD), indicating possible non-inspection-pair edits.  
   - **Conclusion**: The rule assumes K2 toggles CD directly, but exceptions exist. Further evidence is needed.

2. **K3 (BE)**:  
   - In H02, pressing K3 removes CE (not BE) and adds AE (not BE).  
   - In H04, pressing K3 removes CE (not BE) and adds AE (not BE).  
   - **Conclusion**: K3 may target non-inspection-pair tracks (e.g., AE, CE) under certain conditions. This behavior is inconsistent with the stated rule.

3. **K1 (AB)**:  
   - In H06, pressing K1 adds BE instead of AB (step 2).  
   - **Conclusion**: This contradicts the rule that K1 toggles AB. Possible data inconsistency or untested rule.

---

## Notes
- **Primary Rule**: Buttons toggle their inspection-pair track (K1→AB, K2→CD, K3→BE).  
- **Secondary Rule**: If the inspection pair is **disconnected**, the button may add a track connected to one of the stations (e.g., K3 adds AE when BE is disconnected).  
- **Terminal Reward**: Success (reward=1) is achieved if the goal is met within the action budget, even if intermediate steps show inconsistencies.  
- **Data Inconsistencies**: Trajectories like H02 and H04 suggest exceptions to the toggle rule. These cases are unresolved and require further observation.

---

## Conclusion
This skill applies the toggle rule for K1, K2, and K3, with the inspection pair's track being the primary target. Pre-press relationships are classified based on track presence and connectivity. Unresolved cases (e.g., K2 affecting AD, K3 affecting AE/CE) indicate potential exceptions or data inconsistencies. The skill assumes the toggle rule is valid unless contradicted by explicit evidence.