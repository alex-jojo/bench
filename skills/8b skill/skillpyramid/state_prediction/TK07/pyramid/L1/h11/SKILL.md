---
name: state-prediction-tk07-h11
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A & B):**  
  - *HIGH (A > B)*: Δ = [0, -1, +1, 0]  
    (Example: Initial [10,6,3,3] → [10,5,4,3] after V1 opens).  
  - *EQUAL/LOW*: **Unresolved** (no data in trajectory).  

- **V2 (B & C):**  
  - *HIGH (B > C)*: Δ = [0, 0, -1, 0]  
    (Example: Initial [10,5,4,3] → [10,5,3,3] after V2 opens).  
  - *EQUAL/LOW*: **Unresolved** (no data in trajectory).  

- **V3 (C & D):**  
  - *EQUAL (C = D)*: Δ = [0, +1, +1, 0]  
    (Example: Initial [10,5,3,3] → [10,6,4,3] after V3 opens).  
  - *HIGH (C > D)*: Δ = [+1, -1, +1, 0]  
    (Example: Initial [10,6,4,3] → [11,5,5,3] after V3 opens).  
  - *LOW*: **Unresolved** (no data in trajectory).  

**Key Observations:**  
- The delta vectors are applied **simultaneously** to all four tanks, regardless of valve connections.  
- **Unresolved Cases:** Comparison cases not covered in the trajectory (e.g., V1 in EQUAL/LOW, V2 in EQUAL/LOW, V3 in LOW) cannot be inferred from the given data.  
- **Evidence Rules Out:** For example, V1’s delta for HIGH is definitively [0, -1, +1, 0], but no evidence exists to confirm or deny other cases.  

**Note:** This skill applies only to the specific comparison cases and valves observed in the trajectory. Untested possibilities (e.g., V3 in LOW) remain valid unless further data is provided.

### Workflow
1. **Identify Valve and Comparison Case:**  
   - Determine the specified valve (V1, V2, or V3) and compare its connected tanks (A-B, B-C, or C-D).  
   - Classify the comparison as HIGH, EQUAL, or LOW.  

2. **Delegate Delta Application:**  
   [reuse skill: valve-delta-application | when: valve is specified to open | provides: delta vector application]  
   - Pass the current tank levels, valve, and comparison case to the `valve-delta-application` skill.  
   - Retrieve the predefined delta vector for the valve-comparison case.  

3. **Apply Delta and Clamp Values:**  
   - Use the delta vector from `valve-delta-application` to update all four tanks simultaneously.  
   - Clamp any negative values to zero.  

### Constraints / Guardrails  
- Only use predefined delta vectors for resolved comparison cases (e.g., V1-HIGH, V3-HIGH).  
- Unresolved cases (EQUAL/LOW for V1/V2, LOW for V3) must be explicitly marked as unresolved.  
- Ensure the `valve-delta-application` skill is available for delta vector application.
