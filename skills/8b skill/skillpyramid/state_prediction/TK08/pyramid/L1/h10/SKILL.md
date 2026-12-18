---
name: state-prediction-tk08-h10
description: |
  Predicts tank levels after valve operation using standardized delta vectors from shared skill
---

### Skill: Observed Valve Delta Rules and Clamping Behavior with Reuse

**Supported Rules:**
- **Valve V2 (B-C):**
  - **EQUAL (B = C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 EQUAL | provides: delta vector]
  - **LOW (B < C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 LOW | provides: delta vector]
  - **HIGH (B > C):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V2 HIGH | provides: delta vector]

- **Valve V3 (C-D):**
  - **HIGH (C > D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 HIGH | provides: delta vector]
  - **LOW (C < D):** [reuse skill: valve-delta-vectors-for-comparison-cases | when: V3 LOW | provides: delta vector]

**Clamping Behavior:**  
All updates are clamped to zero if negative. For example, in **trajectory H10**, opening V3 with HIGH comparison on [0,1,3,1] applies delta [-1, 0, 0, -1], but A (0 → -1) is clamped to 0, and D (1 → 0).

**Unresolved Cases:**  
- **V2 HIGH** (B > C): No evidence in H10; could involve B increasing and C decreasing.  
- **V3 LOW** (C < D): No evidence in H10; could involve C increasing and D decreasing.  

**Citations:**  
- **H10 Step 1:** V2 EQUAL → [valve-delta-vectors-for-comparison-cases | when: V2 EQUAL]  
- **H10 Step 3:** V2 LOW → [valve-delta-vectors-for-comparison-cases | when: V2 LOW]  
- **H10 Step 2 & 4:** V3 HIGH → [valve-delta-vectors-for-comparison-cases | when: V3 HIGH] (clamped for A/D)

**Key Insight:**  
Valve deltas are retrieved from the shared skill based on valve and comparison case, with clamping ensuring levels ≥ 0. Unobserved cases (e.g., V2 HIGH, V3 LOW) require further testing.
