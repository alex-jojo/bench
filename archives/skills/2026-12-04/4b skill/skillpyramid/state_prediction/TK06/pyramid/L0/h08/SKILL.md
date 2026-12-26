---
name: state-prediction-tk06-h08
description: |
  **Skill Output:**
---

**Skill Output:**

The observed rules for valve effects are based on the provided trajectory:

1. **V1 (A & B):**  
   - **HIGH (A > B):** A +1, B 0, C -1, D +1.  
   - **EQUAL (A = B):** Not observed.  
   - **LOW (A < B):** Not observed.  

2. **V2 (B & C):**  
   - **LOW (B < C):** A +1, B 0, C -1, D -1.  
   - **EQUAL (B = C):** A +1, B 0, C 0, D 0.  
   - **HIGH (B > C):** A 0, B 0, C +1, D -1.  

3. **V3 (C & D):**  
   - **LOW (C < D):** All tanks 0.  
   - **EQUAL (C = D):** Not observed.  
   - **HIGH (C > D):** Not observed.  

**Unresolved Cases:**  
- V1's EQUAL and LOW comparisons, V3's EQUAL and HIGH comparisons lack data.  
- The skill assumes the described rules apply when applicable, but untested scenarios (e.g., V1 EQUAL, V3 HIGH) cannot be confirmed.  

**Trajectory IDs:**  
- **H08** confirms the rules for V2 (LOW, EQUAL, HIGH) and V1 (HIGH).  
- **H08** also confirms V3's LOW comparison.  

**Note:** The changes are applied simultaneously to all tanks, with negative values clamped to 0.
