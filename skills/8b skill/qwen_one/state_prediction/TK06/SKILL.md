

### Skill: Valve Delta Based on Comparison  
**Applicability:**  
- **Valve V1 (A and B):**  
  - **Comparison HIGH (A > B):** Δ = [0, 0, 0, 0]  
  - **Comparison EQUAL (A == B):** Δ = [1, 0, 0, 0]  
  - **Comparison LOW (A < B):** Δ = [-1, 0, 0, 0]  
- **Valve V2 (B and C):**  
  - **Comparison HIGH (B > C):** Δ = [0, 0, 0, 0]  
  - **Comparison EQUAL (B == C):** Δ = [1, 0, 0, 0]  
  - **Comparison LOW (B < C):** Δ = [-1, 0, 0, 0]  
- **Valve V3 (C and D):**  
  - **Comparison HIGH (C > D):** Δ = [0, 0, 0, 0]  
  - **Comparison EQUAL (C == D):** Δ = [1, 0, 0, 0]  
  - **Comparison LOW (C < D):** Δ = [-1, 0, 0, 0]  

**Unresolved Cases:**  
- **High comparison scenarios** (e.g., V2 with B > C) show no change in tank levels, but this contradicts some examples (e.g., H05's V2 step where C decreased).  
- **Delta consistency:** The pattern assumes all valves affect tank A uniformly, which may not align with all trajectories (e.g., H02's V3 step where A increased despite C == D).  

**Evidence:**  
- **Trajectory H01 (V2, EQUAL):** Δ = [1, 0, 0, 0] (A increased).  
- **Trajectory H02 (V1, LOW):** Δ = [-1, 0, 0, 0] (A decreased).  
- **Trajectory H03 (V3, EQUAL):** Δ = [1, 0, 0, 0] (A increased).  

This skill assumes a uniform delta for all valves based on comparison, but further validation is needed for high-comparison cases and other valve-specific behaviors.