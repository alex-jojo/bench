---
name: state-prediction-tk12-h12
description: |
  Skill: Valve Action Rules for Tank Level Changes with Reuse of Tank Comparison Adjustment
---

### Skill: Valve Action Rules for Tank Level Changes

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **HIGH (B > C):**  
     - [reuse skill: adjust-left-tank-by-comparison | when: B > C | provides: adjust B by -1]  
     - A increases by 1, D decreases by 1.  
     *Example:* Trajectory H12, Step 1: [7,4,2,8] → [8,3,2,7].  
   - **EQUAL (B = C):**  
     - C increases by 1, other tanks remain unchanged.  
     *Example:* Trajectory H12, Step 3: [9,2,2,6] → [9,2,3,6].  
   - **LOW (B < C):**  
     - [reuse skill: adjust-left-tank-by-comparison | when: B < C | provides: adjust B by +1]  
     - C increases by 1, D decreases by 1.  
     *Example:* Trajectory H12, Step 4: [9,2,3,6] → [9,2,4,5].  

2. **Valve V3 (C & D):**
   - **LOW (C < D):**  
     - [reuse skill: adjust-left-tank-by-comparison | when: C < D | provides: adjust C by +1]  
     - A and B increase by 1, D remains unchanged.  
     *Example:* Trajectory H12, Step 5: [9,2,4,5] → [10,3,3,5].  

**Applicability:**  
These rules apply when the specified valve is opened **exactly once**, and other valves are inactive. The changes occur **simultaneously** for all four tanks based on the comparison between the connected tanks.  

**Unresolved Cases:**  
- **Valve V2 with EQUAL or LOW:**  
  - For EQUAL, the rule for C increasing by 1 is confirmed, but no other changes (e.g., A or D) are observed.  
  - For LOW, the rule for C increasing and D decreasing is confirmed, but no other changes (e.g., A) are observed.  
- **Valve V3 with HIGH or EQUAL:**  
  - Only the LOW case is tested; other comparisons are untested.  
- **Valve V1 (A & B):**  
  - No data is provided to infer its behavior.  

**Evidence-Based Constraints:**  
- The observed changes for V2 and V3 are consistent with the given trajectory.  
- The rules are **specific to the comparisons** between connected tanks and **do not generalize** to untested scenarios.  
- **Negative outcomes (e.g., reward=0)** do not invalidate the rules but indicate the goal was not met, possibly due to insufficient steps or incorrect valve choices.  

**Example:**  
If V2 is opened on [5,3,2,4] (B=3 > C=2), the result would be [6,2,2,3].  

**Note:** This skill is derived from the provided trajectory and does not assume untested cases.
