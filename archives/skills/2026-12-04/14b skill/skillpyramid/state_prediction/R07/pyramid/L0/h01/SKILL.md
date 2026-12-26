---
name: state-prediction-r07-h01
description: |
  Provisional Skill for Button Actions
---

### Provisional Skill for Button Actions

**Observed Rules and Evidence:**

- **K2 (CD) toggles connectivity between C and D:**
  - When **direct** (CD present, step 1), pressing K2 **removes CD**.
  - When **indirect** (C-D connected via A, step 5), pressing K2 **removes AD** (a bridge track).
  - When **disconnected** (C-D not connected, step 6), pressing K2 **adds BE** (an unrelated track; this may be an untested or anomalous outcome).

- **K1 (AB) toggles connectivity between A and B:**
  - When **indirect** (A-B connected via D, step 2), pressing K1 **removes BD** (a bridge track).
  - When **disconnected** (A-B not connected, step 4), pressing K1 **adds AC** (a new track, not directly AB; this may be an untested outcome).

- **K3 (BE) toggles connectivity between B and E:**
  - When **disconnected** (step 3), pressing K3 **adds DE** (an unrelated track; this may be an untested outcome).

**Unresolved Cases:**
- The effect of pressing a button (e.g., K2 in step 6) can involve adding tracks unrelated to the inspection pair (e.g., BE instead of CD). This is not ruled out but remains untested in this trajectory.
- The action of removing a bridge track (e.g., BD in step 2) when the pair is indirect is supported by the evidence (step 2), but adding a non-bridge track (e.g., AC in step 4) is not yet confirmed as a consistent rule.

**Applicability:**
- Direct toggling of the inspection pair's track (e.g., CD in step 1) is supported.
- Removing bridge tracks when the pair is indirectly connected is supported (step 2).
- Adding unrelated tracks when the pair is disconnected is untested and may require further observation.

**Trajectory Evidence:**
- **H01** steps 1–6 show that button presses can affect the inspection pair's track or unrelated tracks, depending on the current network state. The skill must account for both tested and untested possibilities.
