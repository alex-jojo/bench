# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating ordered conditions involving service failures, business impact, and urgency indicators.

## Possible Strategies
Apply the three ordered conditions from the task structure:
1. Check if (a AND b AND c) is true → P0
2. Check if (d AND e AND f) is true → P1
3. Default to P3 if all conditions fail

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Ordered condition hierarchy (a+b+c > d+e+f > default) with explicit priority mappings.
- **MX-mx10-h20**: Urgency indicators like "act immediately" and sender role (executive) influence priority when paired with deadlines.

## Execution Checklist
1. **Check Condition 1**: 
   - a (service failure) = true
   - b (business affected) = false
   - c (no workaround) = true
   - **Result**: (a AND b AND c) = false → Condition 1 not met

2. **Check Condition 2**:
   - d (deadline) = false
   - e (executive sender) = true
   - f (urgent request) = true
   - **Result**: (d AND e AND f) = false → Condition 2 not met

3. **Default Rule**:
   - All conditions false → Assign **P3**

## Cautions
- Strictly follow condition evaluation order: higher-priority conditions (a+b+c) override lower ones (d+e+f).
- Do not assume additional facts not explicitly stated in the email (e.g., no deadline is explicitly mentioned).
- **f** (urgent request) alone does not trigger P0/P1 unless paired with **a** or **d**.

Current observations and environment feedback always override this skill.