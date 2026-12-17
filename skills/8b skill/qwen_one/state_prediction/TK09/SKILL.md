

### Skill: Valve Delta Rules for Tank Level Changes

**Rules:**
- **V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B increases by 1.
  - **EQUAL (A = B):** B increases by 1, A stays same.
  - **LOW (A < B):** A increases by 1, B decreases by 1.
- **V2 (B and C):**
  - **HIGH (B > C):** B decreases by 1, C increases by 1.
  - **EQUAL (B = C):** C increases by 1, B stays same.
  - **LOW (B < C):** B increases by 1, C decreases by 1.
- **V3 (C and D):**
  - **HIGH (C > D):** C decreases by 1, D increases by 1.
  - **EQUAL (C = D):** D increases by 1, C stays same.
  - **LOW (C < D):** C increases by 1, D decreases by 1.

**Applicability:**
- Applies to all four tanks, with deltas for non-connected tanks set to 0.
- **Note:** Trajectory H01's first step shows an unexpected A decrease, which may indicate an error in the example or an unaccounted rule. However, the derived rules align with most other trajectories (e.g., H02, H03, H06, H07) and provide consistent behavior for valves V2 and V3.

**Unresolved Cases:**
- **H01's first step** (V2, EQUAL) shows A decreasing by 1, which contradicts the rule (non-connected tanks should remain unchanged). This may be a data anomaly or an unobserved rule affecting all tanks, but no further evidence is available to resolve it.