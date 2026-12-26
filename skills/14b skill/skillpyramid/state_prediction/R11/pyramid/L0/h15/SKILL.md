---
name: state-prediction-r11-h15
description: |
  Skill: Button Press Effects Based on Inspection Pair Relationships
---

### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules:**
1. **K1 (AB):**
   - **Disconnected (A-B):** Removes a track connected to **D** (e.g., CD in trajectory H15, step 3).
   - **Indirect (A-B via E):** Adds **BE** (trajectory H15, step 6).

2. **K2 (CD):**
   - **Direct (C-D):** Removes a track connected to **D** (e.g., AD in trajectory H15, step 2).
   - **Indirect (C-D via E):** Adds **CD** (trajectory H15, step 8).
   - **Disconnected (C-D):** Adds a track connected to **D** (e.g., DE in trajectory H15, step 5).

3. **K3 (BE):**
   - **Indirect (B-E via D-C-E):** Removes a track connected to **E** (e.g., CE in trajectory H15, step 1).
   - **Disconnected (B-E):** Adds a track connected to **E** (e.g., AE in trajectory H15, step 4).

**Unresolved Cases:**
- **K3 (BE) when direct (B-E):** Pressing K3 when B-E is directly connected adds **AC** (trajectory H15, step 7). This is observed once but lacks additional evidence to confirm it as a consistent rule.

**Observations from Trajectory H15:**
- The actions align with the inspection pair's relationship (direct/indirect/disconnected) and target tracks connected to the inspection pair's stations (e.g., removing CE for K3 when B-E is indirect).
- Confirmed rules are supported by multiple steps (e.g., K2's behavior across steps 2, 5, 8).
- The rule for K3 when direct (step 7) is unverified due to insufficient data.
