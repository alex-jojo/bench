---
name: state-prediction-r04-h02
description: |
  Provisional Skill for Instance H02
---

### Provisional Skill for Instance H02

**Observed Rules:**

1. **K1 (AB):**  
   - *If the relationship between A and B is disconnected (no direct track), pressing K1 adds the AB track.*  
   - **Evidence:** Step 2 (before: no AB, after: AB added).

2. **K2 (CD):**  
   - *If the relationship between C and D is indirect (connected via other stations), pressing K2 removes a track in the indirect path (e.g., BD).*  
   - **Evidence:** Step 3 (before: C-D connected via B-D; after: BD removed, disconnecting C-D).

3. **K3 (BE):**  
   - *If the relationship between B and E is direct (BE present), pressing K3 removes BE.*  
   - **Evidence:** Step 1 (BE present → removed).  
   - *If the relationship is disconnected (BE absent), pressing K3 adds a track (e.g., DE) not directly related to the inspection pair (BE).*  
   - **Evidence:** Step 4 (BE absent → DE added).  
   - **Uncertainty:** The target track (DE) is not the inspection pair (BE), suggesting this action may not follow a strict pattern. Further data is needed to confirm the rule.

**Unresolved Cases:**  
- **K3 (BE) when disconnected:** The added track (DE) is unrelated to the inspection pair (BE). This could indicate a rule targeting other tracks or a data anomaly. No other instances are available to confirm this behavior.  
- **K2 (CD) when disconnected:** Not tested in this trajectory. If C and D are disconnected, the effect is unknown.

**Conclusion:**  
The skill supports deterministic rules for K1 and K2 based on pre-press relationships. K3’s behavior is partially consistent but requires further testing to clarify its target track when the inspection pair is disconnected.  

**Trajectory IDs:** H02 (Steps 1–4)  
**Observations:**  
- K1 adds AB when A-B are disconnected.  
- K2 removes BD when C-D are indirectly connected.  
- K3 removes BE when direct, but adds DE when disconnected (ambiguous rule).
