---
name: state-prediction-r03-h04
description: |
  Provisional Skill for Instance H04
---

### Provisional Skill for Instance H04

**Rule Table (Observed Patterns):**

| Button | Inspection Pair | Pre-Press Relationship | Operation | Target Track | Trajectory Evidence |
|--------|------------------|------------------------|-----------|--------------|---------------------|
| K1     | AB               | Indirect               | Remove    | BE           | Step 1 (H04)        |
| K3     | BE               | Indirect               | Remove    | BC           | Step 2 (H04)        |
| K2     | CD               | Disconnected           | Remove    | BD           | Step 3 (H04)        |
| K1     | AB               | Disconnected           | Add       | AC           | Step 4 (H04)        |
| K2     | CD               | Indirect               | Add       | CD           | Step 5 (H04)        |
| K3     | BE               | Disconnected           | Add       | DE           | Step 6 (H04)        |

---

**Supported Rules:**
- **When the inspection pair is disconnected**, the button **adds a track** involving one of the pair's stations (e.g., K1 adds AC for AB, K3 adds DE for BE).
- **When the inspection pair is indirect**, the button **removes a track** that is part of the existing indirect path (e.g., K1 removes BE for AB, K3 removes BC for BE).
- **When the inspection pair is direct**, the button **removes the direct track** (not observed in this trajectory).

---

**Unresolved Cases:**
- Step 2 (K3, BE indirect) removes BC, which is not part of the BE indirect path (B-E via A). This may indicate an untested possibility or a rule not fully captured by the trajectory.
- Step 3 (K2, CD disconnected) removes BD, which is connected to D (part of CD). This aligns with the "remove track connected to inspection pair" pattern but lacks explicit confirmation.

---

**Conclusion:**
The skill prioritizes **adding tracks** to connect disconnected pairs and **removing tracks** from indirect paths. This approach successfully achieved the goal in H04. However, exceptions like step 2 suggest that further evidence is needed to confirm all cases. Apply the rule for **disconnected pairs → add track involving one station** and **indirect pairs → remove track from existing path**.
