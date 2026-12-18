---
name: state-prediction-tk11-h06
description: |
  Skill: Valve Delta Rules and Observations with Reuse
---

[reuse skill: valve-delta-rules | when: valve action and comparison case are known | provides: fixed delta vectors for V1, V2, V3]

#### Supported Rules
1. **Valve V1 (A-B connection)**:
   - **Comparison Case: LOW (A < B)**  
     *Example*: Step 4 (before `[3,11,7,4]`, after `[4,10,7,5]`). A increased by 1, B decreased by 1, D increased by 1.  
     *Note*: D's change (+1) is unexplained but consistent with this rule.

2. **Valve V2 (B-C connection)**:
   - **Comparison Case: HIGH (B > C)**  
     *Example*: Steps 1 and 2 (D decreased by 1 each time).  
     *Note*: B and C remain unchanged, suggesting the rule applies only to D.

3. **Valve V3 (C-D connection)**:
   - **Comparison Case: HIGH (C > D)**  
     *Example*: Step 5 (C decreased by 1, D unchanged).  
     *Note*: Step 3 contradicts this rule, indicating an unresolved case.

#### Unresolved Cases
- **Valve V3 in HIGH Case (Step 3)**:  
  The delta vector `[0, 0, -1, 0]` would reduce C by 1, but the after state shows no change. This suggests either an error in the trajectory or an additional rule (e.g., zeroing out changes if tanks are already at minimum level).

#### Key Observations
- D's level is often affected by valve actions, even when not directly connected.  
- The delta vectors are fixed per valve and comparison case, but some cases (like V3 in HIGH) have conflicting data.  
- The trajectory achieves the goal within the budget, validating the rules for V1 and V2.
