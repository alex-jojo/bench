---
name: state-prediction-r12-h17
description: |
  Provisional Skill for Button Actions with CD Toggle Delegation
---

### Provisional Skill for Button Actions with CD Toggle Delegation

**Supported Rules:**
1. **For K2 (CD):**
   [reuse skill: toggle-cd-track | when: button K2 pressed | provides: toggle CD track based on pre-press relationship]

2. **For K1 (AB):**
   - If the inspection pair (AB) is **disconnected** (no track AB or indirect connection), pressing K1 **adds a track from A to a station connected to B** (e.g., AE in step 3).
   - If the inspection pair (AB) is **indirect** (e.g., connected via E), pressing K1 **adds the direct track AB** (step 5).
   - *Unresolved:* When AB is **direct** (track AB exists), pressing K1 removes a different track (e.g., CE in step 6). This behavior is untested and may vary.

3. **For K3 (BE):**
   - If the inspection pair (BE) is **direct** (track BE exists), pressing K3 **adds a track unrelated to BE** (e.g., AD in step 4). This is untested and may not be generalizable.
   - *Unresolved:* When BE is **indirect** (connected via A), pressing K3 removes a different track (e.g., CE in step 6). No clear pattern is established.

**Applicability:**
- The rule for **K2** (CD) is now explicitly delegated to the `toggle-cd-track` skill, which is validated by trajectory evidence (steps 1 and 8).
- Rules for **K1** (AB) are partially supported but require further testing for direct relationships.
- **K3** (BE) lacks sufficient evidence to determine a consistent rule.

**Unresolved Cases:**
- K1's behavior when AB is **direct** (step 6) and K3's behavior for indirect BE remain untested and may not follow observed patterns. These cases require additional data to confirm or refute.
