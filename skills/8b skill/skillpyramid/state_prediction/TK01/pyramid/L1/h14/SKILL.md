---
name: state-prediction-tk01-h14
description: |
  Skill: Valve Behavior Based on Comparison using standardized adjustment rules
---

### Skill: Valve Behavior Based on Comparison

**Purpose**  
Execute valve operations by delegating to standardized tank level adjustment rules based on pairwise comparisons.

**When to Use**  
When a valve (V1, V2, or V3) is opened in trajectory `H14`, compare its connected tanks and apply adjustments through the standardized skill.

**Inputs / Expected Context**  
- Current levels of all four tanks (A, B, C, D).  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify connected tanks** for the opened valve:  
   - V1: Tanks A and B  
   - V2: Tanks B and C  
   - V3: Tanks C and D  
2. **Trigger the standardized adjustment skill**:  
   ```text
   [reuse skill: valve-comparison-adjustment | when: valve opens | provides: comparison-based level adjustments]
   ```  
3. **Pass the valve and connected tanks** to the referenced skill for processing.  

**Verification**  
- Confirm adjustments match the comparison type (LOW, EQUAL, HIGH) for the connected tanks.  
- Ensure tank levels are non-negative after changes.  

**Constraints / Guardrails**  
- Only the specified valve is active; other valves remain inactive.  
- Adjustments apply simultaneously to the connected tanks.  
- No tank level can fall below zero.  

**Output**  
- Updated levels for all four tanks after the valve's adjustment.  

**Caveats**  
- The referenced skill assumes standard adjustment rules; unexplained behavior (e.g., Tank D changes during V2 operation) may require further investigation.  
- Trajectory `H14` relies on observed patterns, but individual steps may have unverified assumptions.
