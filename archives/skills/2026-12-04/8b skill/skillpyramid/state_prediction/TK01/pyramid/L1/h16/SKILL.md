---
name: state-prediction-tk01-h16
description: |
  Predicts tank level changes when a valve opens by reusing standardized comparison-based adjustment logic for V1/V2/V3 valves.
---

### Skill: Valve Behavior Based on Tank Comparisons

**Purpose**  
Predict tank level changes when a valve opens by leveraging standardized comparison-based adjustments for V1/V2/V3 valves.

**When to Use**  
When a valve (V1, V2, or V3) is opened in a system with connected tanks requiring level adjustments based on pairwise comparisons.

**Inputs / Expected Context**  
- Current levels of the two connected tanks (left and right).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Compare the left and right tank levels** (before the valve opens).  
2. **Invoke the valve-comparison-adjustment skill** with the valve type and tank levels:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: valve opens | provides: level adjustments]
   ```  
3. **Apply the returned adjustments** to the connected tanks.  
4. **Clamp values** to ensure no tank level drops below zero.  

**Verification**  
- Confirm adjustments match the comparison type (LOW, EQUAL, HIGH).  
- Ensure tank levels are non-negative after changes.  
- Validate that only the specified valve's adjustment logic is applied.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  
- EQUAL comparisons for all valves and V3's behavior remain untested.  

**Output**  
- Updated levels for the two connected tanks after the valve's adjustment.
