---
name: state-prediction-r06-h11
description: |
  Skill for Trajectory H11
---

### Skill for Trajectory H11

**Observed Rules:**
1. **K3 (BE) Button:**
   - [reuse skill: button-toggle-be-track | when: K3 pressed | provides: toggle BE track presence]
   - **Disconnected Relationship (B-E not connected):** Removes an unrelated track (AD) (Step 4). *Unconfirmed; this may be an untested case.*

2. **K1 (AB) Button:**
   - **Disconnected Relationship (A-B not connected):** Adds the AB track (Step 7).
   - **Indirect Relationship (A-B connected via D-E-B):** Adds the CD track (Step 2). *Unrelated to AB, but observed.*

3. **K2 (CD) Button:**
   - **Disconnected Relationship (C-D not connected):** Adds the DE track (Step 1), indirectly connecting C-D via E.
   - **Direct Relationship (CD present):** Adds the BC track (Step 5), indirectly connecting B-C.

**Unresolved Cases:**
- **K3 (BE) Disconnected:** The removal of AD (Step 4) is unrelated to BE. This may be an untested possibility or an edge case.
- **K1 (AB) Indirect:** The addition of CD (Step 2) is not directly tied to AB, suggesting a possible alternative rule or untested behavior.

**Conclusion:**  
The button actions are partially predictable based on the relationship between the inspection pair's stations. **K3 (BE)** reliably toggles the BE track via the `button-toggle-be-track` skill. **K1 (AB)** and **K2 (CD)** show less consistency, often adding unrelated tracks when the relationship is indirect or disconnected. These cases require further testing to confirm the rules.
