

### Skill: Toggle Inspection Pair Track Based on Relationship

**Rule Table:**
- **Action:** Press the button corresponding to the inspection pair.
- **Relationship Check:** Determine if the inspection pair's stations are **direct**, **indirect**, or **disconnected**.
- **Operation:**
  - **Direct:** Remove the track between the inspection pair's stations.
  - **Indirect/Disconnected:** Add the track between the inspection pair's stations.

**Applicability:**
- This rule applies to all buttons (K1: AB, K2: CD, K3: BE) and is consistent across trajectories where the inspection pair's track is directly modified (e.g., H01, H03, H05, H13, H19).
- **Counterexamples** (e.g., H01 Step 2, H02 Step 1) show discrepancies where the rule might not hold due to indirect edits (e.g., adding AD instead of CD). However, these cases may involve overlapping relationships or secondary effects not fully captured by the inspection pair alone.

**Unresolved Cases:**
- When the inspection pair is **indirectly connected**, the rule assumes adding the direct track, but some trajectories (e.g., H01 Step 2) show edits to unrelated tracks (AD instead of CD). This suggests the rule may be incomplete or that secondary relationships influence the edit target.

**Citations:**
- **Supporting Trajectories:** H01 (K3 removes BE), H03 (K3 adds BE), H05 (K3 adds BE), H13 (K3 removes BE), H19 (K2 adds CD).
- **Counterexamples:** H01 Step 2 (K2 adds AD instead of CD), H02 Step 1 (K3 removes DE instead of adding BE).