---
name: state-prediction-tk03-h01
description: |
  Skill: Valve Adjustment Rules Based on Comparison with Reused Core Logic
---

### Skill: Valve Adjustment Rules Based on Comparison  

**Rules Extracted from Trajectory H01:**  
1. **Valve V2 (B-C):**  
   - **LOW (B < C):**  
     - [reuse skill: valve-comparison-adjustment | when: V2 LOW | provides: B↓/C↑]  
   - **EQUAL (B = C):**  
     - [reuse skill: valve-comparison-adjustment | when: V2 EQUAL | provides: B↓/C↓]  
   - **HIGH (B > C):**  
     - **Unresolved** (no data in trajectory).  

2. **Valve V3 (C-D):**  
   - **EQUAL (C = D):**  
     - [reuse skill: valve-comparison-adjustment | when: V3 EQUAL | provides: C↓/D→]  
   - **LOW (C < D):**  
     - [reuse skill: valve-comparison-adjustment | when: V3 LOW | provides: C↑/D→]  
   - **HIGH (C > D):**  
     - **Unresolved** (no data in trajectory).  

3. **Valve V1 (A-B):**  
   - **HIGH (A > B):**  
     - [reuse skill: valve-comparison-adjustment | when: V1 HIGH | provides: A↑/B→]  
   - **EQUAL (A = B):**  
     - **Unresolved** (no data in trajectory).  
   - **LOW (A < B):**  
     - **Unresolved** (no data in trajectory).  

**Applicability:**  
- These rules apply when the specified valve is opened **exactly once**, with changes to all four tanks occurring **simultaneously**.  
- The comparison is made **before** opening the valve.  

**Unresolved Cases:**  
- **LOW comparisons for V2 and V3, and all comparisons for V1** (except LOW for V1) have **no observed examples** in the trajectory.  
- **Negative levels** are clamped to **zero** (e.g., if a tank would drop below zero, it becomes zero).  

**Evidence:**  
- Trajectory H01 demonstrates that **EQUAL comparisons** for V2 and V3 involve reducing **B/C** (V2) or **C/D** (V3) by 1, while the left tank remains unchanged.  
- **HIGH comparisons** for V2 and V3 involve increasing the **D** tank (V2) or adjusting **C/D** (V3) in specific ways.  
- **LOW comparisons** for V3 and V1 involve increasing the **right** tank (C for V3, B for V1) and decreasing the **D** tank (V1).  

**Limitations:**  
- The rules are **specific to the observed trajectory** and may not generalize to all scenarios.  
- **Untested possibilities** (e.g., HIGH comparisons for V3, HIGH/LOW for V1) require further validation.  
- Resolved cases now delegate to `valve-comparison-adjustment` for consistency with shared logic.  

This skill allows predicting tank level changes for known comparisons but cannot confirm behavior for untested cases.
