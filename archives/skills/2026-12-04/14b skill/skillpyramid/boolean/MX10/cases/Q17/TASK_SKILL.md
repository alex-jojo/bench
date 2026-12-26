# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using predefined conditions and hierarchical evaluation rules.

## Possible Strategies
Evaluate email content against ordered conditions:
1. Service failure + business impact + workaround status (a+b+c)
2. Deadline + executive sender + urgent request (d+e+f)
3. Default fallback (P3)

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Ordered condition hierarchy with explicit priority mappings (a+b+c > d+e+f > P3)
- **MX-mx10-h20**: Deadline detection and sender role verification (executive sender = true)
- **MX-mx10-h06**: Executive sender identification and urgency flag evaluation (urgent request = false)

## Execution Checklist
1. **Identify Facts**:
   - a (service failure): false
   - b (business affected): false
   - c (no workaround): false
   - d (deadline): true
   - e (executive sender): true
   - f (urgent request): false

2. **Condition Evaluation**:
   - **Condition 1**: a AND b AND c → false
   - **Condition 2**: d AND (e OR f) → true (d=true, e=true)
   - **Default**: P3 (only if all conditions false)

3. **Priority Assignment**:
   - First true condition is **Condition 2** → Assign **P1**

## Cautions
- Ensure all six facts are uniquely mapped across conditions
- Verify condition evaluation order strictly follows hierarchy (a+b+c > d+e+f > P3)
- Confirm deadline parsing includes both date and time components
- Executive sender (e) alone does not trigger P0 unless paired with a or d

Current observations and environment feedback always override this skill.