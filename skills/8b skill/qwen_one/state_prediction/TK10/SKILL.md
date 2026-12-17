

### Skill: Predicting Water Level Changes Based on Valve Actions

**Supported Rules:**
- **Valve V1 (A and B):**
  - **HIGH (A > B):** Δ = [1, 0, 0, 1]
  - **EQUAL (A = B):** Δ = [0, 1, 0, 0]
  - **LOW (A < B):** Δ = [0, 1, 0, 1]
  
- **Valve V2 (B and C):**
  - **HIGH (B > C):** Δ = [0, 1, -1, 0]
  - **EQUAL (B = C):** Δ = [0, -1, 0, 1]
  - **LOW (B < C):** Δ = [0, 0, 1, 1]
  
- **Valve V3 (C and D):**
  - **HIGH (C > D):** Δ = [0, 1, -1, 0]
  - **EQUAL (C = D):** Δ = [1, 1, 0, -1]
  - **LOW (C < D):** Δ = [0, 0, 0, 0]

**Applicability:**
- **Comparison Case:** Determined by the assigned tanks of the valve. For example, V1 compares A and B, V2 compares B and C, V3 compares C and D.
- **Delta Application:** The delta vector is applied to **all four tanks** simultaneously, even if the valve only affects two. This ensures consistent updates across all tanks during each valve action.

**Unresolved Cases:**
- **Inconsistencies in Delta Vectors:** Some trajectories (e.g., H03 step 5 for V1) show conflicting deltas for the same comparison case. These may stem from edge cases or unobserved patterns. Further evidence is needed to refine rules for such scenarios.

**Example Trajectory (H01):**
- **Step 1 (V3, EQUAL):** Δ = [1, 1, 0, -1] → [5,2,6,6] → [6,3,6,5]
- **Step 2 (V3, HIGH):** Δ = [0, 1, -1, 0] → [6,3,6,5] → [6,4,5,5]

**Note:** This skill assumes fixed delta vectors per valve and comparison case, derived from observed trajectories. Unresolved cases (e.g., V1 LOW with Δ [0,-1,0,1]) require further validation.