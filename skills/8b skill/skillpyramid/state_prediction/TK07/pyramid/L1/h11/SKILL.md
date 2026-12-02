---
name: state-prediction-tk07-h11
description: |
  Skill: Valve Effect Rules Based on Comparison States with Reused Atomic Adjustment
---

### Skill: Valve Effect Rules Based on Comparison States with Reused Atomic Adjustment

**Supported Rules:**

1. **Valve V1 (A & B):**
   - **HIGH (A > B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 HIGH | provides: A/B adjustment]
   - **LOW (A < B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 LOW | provides: A/B adjustment]
   - **EQUAL (A = B):** [reuse skill: valve-adjustment-based-on-comparison | when: V1 EQUAL | provides: A/B adjustment]

2. **Valve V2 (B & C):**
   - **HIGH (B > C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 HIGH | provides: B/C adjustment]
   - **LOW (B < C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 LOW | provides: B/C adjustment]
   - **EQUAL (B = C):** [reuse skill: valve-adjustment-based-on-comparison | when: V2 EQUAL | provides: B/C adjustment]

3. **Valve V3 (C & D):**
   - **HIGH (C > D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 HIGH | provides: C/D adjustment]
   - **LOW (C < D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 LOW | provides: C/D adjustment]
   - **EQUAL (C = D):** [reuse skill: valve-adjustment-based-on-comparison | when: V3 EQUAL | provides: C/D adjustment]

**Applicability:**  
These rules apply to the observed cases in the trajectory. They delegate all comparison-based adjustments to the canonical `valve-adjustment-based-on-comparison` skill, which handles all valve-comparison combinations with zero-clamping and simultaneous changes.

**Unresolved Cases:**  
- **LOW comparisons** for all valves remain untested and cannot be generalized.  
- **Equal comparisons** for V2 and V3 are only partially tested (V3's EQUAL case is confirmed).  
- **Equal comparisons** for V1 are untested.  

**Evidence:**  
Trajectory **H11** provides direct evidence for the rules above. For example, the HIGH comparison for V3 (C > D) results in A+1, B-1, C+1. However, other scenarios (e.g., LOW comparisons) remain unverified.  

**Conclusion:**  
The rules are valid for the observed cases but cannot be assumed for untested scenarios. Future tasks should validate LOW comparisons and other edge cases.
