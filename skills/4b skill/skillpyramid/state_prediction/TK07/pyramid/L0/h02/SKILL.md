---
name: state-prediction-tk07-h02
description: |
  The supported rules are:
---

The supported rules are:  
- **V1**:  
  - **EQUAL** (A = B): Δ = [1, 1]  
  - **HIGH** (A > B): Δ = [0, -1]  
- **V2**:  
  - **HIGH** (B > C): Δ = [0, -1]  
- **V3**:  
  - **EQUAL** (C = D) or **HIGH** (C > D): Δ = [1, 0]  

Unresolved cases:  
- **V1** when A < B (LOW)  
- **V2** when B < C (LOW)  
- **V3** when C < D (LOW)  

**Trajectory ID H02** confirms these rules for tested cases. For example:  
- V3’s **EQUAL** (C=3, D=3) and **HIGH** (C=3, D=1) both yield Δ = [1, 0].  
- V1’s **EQUAL** (A=9, B=9) and **HIGH** (A=8, B=9) align with Δ = [1, 1] and [0, -1].  
- V2’s **HIGH** (B=9, C=4) matches Δ = [0, -1].  

No evidence rules out alternative explanations for untested cases (e.g., V3’s **LOW** might have a different Δ). The final goal state [11,9,4,1] is achieved via these rules, validating their applicability.
