

### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** Δ = [1, 0, 0, 0]  
     *Example: H05 (A=8→9, B=5→5)*
   - **LOW (A < B):** Δ = [0, 1, 0, -1]  
     *Example: H01 (A=8→7, B=9→9, D=7→6)*
   - **EQUAL (A = B):** Δ = [0, 0, 0, 0]  
     *Example: H03 (no change in A/B)*

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** Δ = [0, 0, -1, 0]  
     *Example: H02 (B=4→4, C=8→7)*
   - **LOW (B < C):** Δ = [-1, -1, +1, 0]  
     *Example: H03 (B=6→5, C=10→11)*
   - **EQUAL (B = C):** Δ = [-1, 0, -1, 0]  
     *Example: H01 (B=8→8, C=8→7)*

3. **Valve V3 (C and D):**
   - **HIGH (C > D):** Δ = [0, 0, -1, +1]  
     *Example: H02 (C=8→7, D=4→5)*
   - **LOW (C < D):** Δ = [0, 0, +1, -1]  
     *Example: H02 (C=8→9, D=4→3)*
   - **EQUAL (C = D):** Δ = [0, 0, -1, -1]  
     *Example: H01 (C=8→7, D=7→7)*

**Applicability:**  
- **Valves V1/V2/V3** apply their respective delta vectors to all four tanks, even if only two are directly connected.  
- **Unresolved Cases:**  
  - **V1 EQUAL:** Some trajectories (e.g., H03) show no change, while others (e.g., H09) show B increases. This may depend on additional factors not captured in the data.  
  - **V2 HIGH:** In H02, B remains unchanged, suggesting potential variability or exceptions.  
  - **V3 EQUAL:** H01 shows C decreases but D remains, which may indicate partial application of rules.  

**Citations:**  
- **H01:** V2 EQUAL → Δ [-1, 0, -1, 0]  
- **H02:** V3 HIGH → Δ [0, 0, -1, +1]  
- **H03:** V2 LOW → Δ [-1, -1, +1, 0]  
- **H05:** V1 HIGH → Δ [1, 0, 0, 0]  
- **H09:** V1 LOW → Δ [0, 1, 0, -1]  

**Note:** This skill assumes consistent delta vectors for each valve and comparison case, with exceptions noted. Apply deltas to all four tanks simultaneously, clamping to zero if necessary.