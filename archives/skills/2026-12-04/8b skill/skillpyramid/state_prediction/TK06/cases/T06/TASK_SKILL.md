# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the relative levels of its connected tanks before the operation.

## Possible Strategies
1. **Identify Valve Connections**: Determine which tanks are connected to the specified valve (V1: A & B; V2: B & C; V3: C & D).
2. **Compare Tank Levels**: Evaluate the comparison result (HIGH, LOW, EQUAL) between the connected tanks using the initial levels.
3. **Apply Valve Rules**: Use the fixed adjustment rules for the valve based on the comparison outcome.
4. **Simultaneous Adjustments**: Apply all calculated changes to the tanks at once.
5. **Clamp Levels**: Ensure no tank level drops below zero.

## Retrieved Lessons
- **Valve V1 (A & B) HIGH Case**: Based on state-prediction-tk06-h18 and state-prediction-tk06-h11, when A > B (HIGH), A increases by 1 while B remains unchanged. This aligns with observed examples where A increases under HIGH conditions.
- **Clamping Rule**: If any tank's level becomes negative after adjustments, set it to zero.

## Execution Checklist
- **Step 1: Validate Comparison**  
  - Confirm the comparison (HIGH, LOW, EQUAL) between the connected tanks using the initial levels.  
  - For V1: Compare A (10) and B (6). Since 10 > 6, the comparison is **HIGH**.

- **Step 2: Apply Valve Rules**  
  - For **V1 HIGH**:  
    - **A increases by 1** (from 10 → 11).  
    - **B remains unchanged** (6).  
    - **C and D are unaffected** (4 and 10 remain the same).

- **Step 3: Clamp Levels**  
  - All tank levels are non-negative after adjustments. No clamping is required.

## Cautions
- **Unresolved Cases**: While V1's HIGH case is supported by multiple skills, ensure consistency with the observed rules.  
- **Indirect Effects**: Avoid applying changes to tanks not directly connected to the valve (e.g., D in this case).  
- **Edge Cases**: If a tank's level would drop below zero, explicitly set it to zero.

Current observations and environment feedback always override this skill.