---
name: state-prediction-tk02-h06
description: |
  **Skill Output:**
---

**Skill Output:**

Based on trajectory H06, the following rules are supported for valve actions and comparison cases:

1. **Valve V1 (A/B):**  
   - **Comparison: LOW (A < B)** → Delta: `[+1, 0, 0, 0]`  
     *Supported by step 3 (before: [8,9,12,9] → after: [9,9,12,9]).*

2. **Valve V2 (B/C):**  
   - **Comparison: LOW (B < C)** → Delta: `[-1, +1, 0, +1]`  
     *Supported by steps 1 and 4 (before: [9,8,11,8] → after: [8,9,11,9]; and before: [9,9,12,9] → after: [8,10,12,10]).*

3. **Valve V3 (C/D):**  
   - **Comparison: HIGH (C > D)** → Delta: `[0, 0, +1, 0]`  
     *Supported by steps 2 and 5 (before: [8,9,11,9] → after: [8,9,12,9]; and before: [8,10,12,10] → after: [8,10,13,10]).*

**Unresolved Cases:**  
- **Valve V1:** Comparison **EQUAL (A = B)** or **HIGH (A > B)**.  
- **Valve V2:** Comparison **EQUAL (B = C)** or **HIGH (B > C)**.  
- **Valve V3:** Comparison **EQUAL (C = D)** or **LOW (C < D)**.  

These cases are not tested in the provided trajectory and cannot be inferred from the given data. The rules for these scenarios remain unconfirmed.
