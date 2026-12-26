---
name: state-prediction-r11-h07
description: |
  Provisional Skill for Instance H07
---

### Provisional Skill for Instance H07

**Rule Table Inference:**

| Button | Inspection Pair | Pre-Press Relationship | Operation       | Target Track         | Evidence (Trajectory Steps) |
|--------|------------------|-------------------------|-----------------|----------------------|-----------------------------|
| K1     | AB               | Direct                  | Remove AB       | AB                   | Step 1 (H07: AB removed)    |
| K1     | AB               | Disconnected            | Remove AC       | AC                   | Step 6 (H07: AC removed)    |
| K2     | CD               | Indirect                | Add CD          | CD                   | Step 2 (H07: CD added)      |
| K2     | CD               | Direct                  | Remove AD       | AD                   | Step 5 (H07: AD removed)    |
| K2     | CD               | Disconnected            | Add DE          | DE                   | Step 7 (H07: DE added)      |
| K3     | BE               | Indirect                | Remove CE       | CE                   | Step 1 (H07: CE removed)    |
| K3     | BE               | Disconnected            | Add AE          | AE                   | Step 4 (H07: AE added)      |

**Supported Rules:**
- **Direct Relationship:** Remove the direct track (e.g., K1 removes AB when AB exists).
- **Indirect Relationship:** Remove a track that is part of the indirect path (e.g., K3 removes CE to break B-E via A-C-E).
- **Disconnected Relationship:** Add a track to connect one station in the inspection pair to the network (e.g., K3 adds AE to connect E to A when B-E are disconnected).

**Applicability:**
- Rules apply to the inspection pair assigned to the button (e.g., K1 always checks AB, K2 checks CD, K3 checks BE).
- Operations (add/remove) depend on the pre-press relationship of the inspection pair.

**Unresolved Cases:**
- **K1 (AB) with Indirect Relationship:** No observed evidence; trajectory only shows K1 with direct or disconnected relationships.
- **K3 (BE) with Direct Relationship:** Not tested; no step in H07 has BE as a direct track.

**Conclusion:**
This skill prioritizes disconnecting direct links, breaking indirect paths, and reconnecting disconnected stations by adding tracks to the network. It assumes the target track is chosen to align with the inspection pair's stations and their current connectivity.
