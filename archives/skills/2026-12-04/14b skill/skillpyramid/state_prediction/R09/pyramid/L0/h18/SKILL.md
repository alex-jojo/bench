---
name: state-prediction-r09-h18
description: |
  Provisional Skill for Instance H18
---

### Provisional Skill for Instance H18

**Supported Rules:**
- **K2 (CD) removes CD when it exists.**  
  *Evidence:* In step 1, the initial map includes CD. Pressing K2 removes CD, resulting in `["AB", "BC"]`.

- **K3 (BE) adds BE when the pair is disconnected.**  
  *Evidence:* In step 2, B and E are disconnected (no path). Pressing K3 adds BE, resulting in `["AB", "BC", "BE"]`.

- **K1 (AB) adds DE when the pair is direct.**  
  *Evidence:* In step 4, AB is direct. Pressing K1 adds DE, resulting in `["AB", "BC", "BD", "BE", "DE"]`.

**Unresolved Cases:**
- **K2 (CD) in step 3 adds BD instead of CD.**  
  *Observation:* CD is disconnected, but the action adds BD. This contradicts the expected toggle of CD. No evidence supports this behavior, and it may reflect an error or untested logic.

- **K3 (BE) in step 5 removes BE but the track remains.**  
  *Observation:* BE is direct, but pressing K3 does not remove it. This contradicts the toggle rule and may indicate incomplete data or alternative behavior.

**Conclusion:**  
Pressing a button toggles the track between the assigned pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). This is supported for K2 (step 1) and K3 (step 2). However, step 3 and 5 show inconsistencies that require further testing. The skill assumes the toggle rule unless contradicted by explicit evidence.
