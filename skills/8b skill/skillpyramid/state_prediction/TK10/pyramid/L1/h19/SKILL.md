---
name: state-prediction-tk10-h19
description: |
  Skill: Valve Impact Rules with Reused Tank Comparison Adjustment
---

### Skill: Valve Impact Rules with Reused Tank Comparison Adjustment

#### **Supported Rules**
- **Valve V1 (A and B):**  
  - **HIGH (A > B):** Increase tank A by 1.  
  - **LOW (A < B):** Increase tank B by 1.  
  - **EQUAL (A = B):** No change.  

- **Valve V2 (B and C):**  
  - **HIGH (B > C):** Decrease tank B by 1.  
  - **LOW (B < C):** Decrease tank C by 1.  
  - **EQUAL (B = C):** No change.  

- **Valve V3 (C and D):**  
  - **HIGH (C > D):** Decrease tank C by 1.  
  - **LOW (C < D):** Increase tank D by 1.  
  - **EQUAL (C = D):** No change.  

#### **Applicability**
- **V1:** Observed in steps 2, 4, 5, 6, and 7. When A > B, A increases by 1 (e.g., [6,3] → [7,3]).  
- **V3:** Observed in step 1. When C > D, C decreases by 1 (e.g., [8,5] → [7,5]).  
- **V2:** Observed in step 3. When B < C, C decreases by 1 (e.g., [3,6] → [3,5]).  

#### **Unresolved Cases**
- **V2 Behavior:** In step 3, the after state shows D increased by 1, which contradicts the expected effect of V2 (B and C). This suggests an inconsistency in the provided trajectory or an untested rule for V2.  
- **V1 in Step 7:** The after state shows B decreased by 1, which does not align with the rule (A > B → A increases). This may indicate an untested case or a typo in the data.  

#### **Evidence from Trajectory**
- **Trajectory H19 (ID: H19):** The recorded steps validate the rules for V1 and V3. However, the anomaly in step 3 (V2 affecting D) and step 7 (V1 affecting B) highlight unresolved possibilities. These cases cannot establish definitive rules but suggest the need for further testing.  

[reuse skill: tank-comparison-adjustment | when: valve opens | provides: tank level adjustments]

## Workflow
1. **Identify Valve:** Determine which valve (V1, V2, or V3) is being opened.  
2. **Trigger Shared Logic:** Use the `tank-comparison-adjustment` skill to handle the comparison and adjustment for the specified valve.  
3. **Apply Changes:** The shared skill will compare the connected tanks, apply the valve-specific adjustment rules, and update all tank levels simultaneously with clamping to zero if needed.  

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  
- The shared skill must be used for all comparison and adjustment logic.
