# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, workaround status, deadlines, sender role, and urgency requests.

## Possible Strategies
Evaluate three ordered conditions:
1. Service failure + business impact + workaround status (a+b+c)
2. Deadline + executive sender + urgent request (d+e+f)
3. Default fallback (P3)

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Ordered condition hierarchy with explicit priority mappings (a+b+c > d+e+f > P3)
- **MX-mx10-h20**: Deadline and urgency request interpretation (d+f triggers P1 if a+b are false)
- **MX-mx10-h06**: Service failure + business impact (a+b) overrides other conditions and triggers P0 if c is true

## Execution Checklist
1. **Check Condition 1 (a+b+c)**:
   - If **a (service failure)** and **b (business impact)** are true:
     - If **c (no workaround)** is also true → Assign **P0**
     - If **c** is false → Assign **P1**
   - If **a** or **b** is false → Proceed to Condition 2

2. **Check Condition 2 (d+e+f)**:
   - If **d (deadline)** is true and paired with **e (executive)** or **f (urgent request)** → Assign **P1**
   - If **a** is true and paired with **d** or **e/f** → Assign **P0**
   - If **d** is true but **e/f** are false → Assign **P2**

3. **Default Rule**:
   - If all conditions are false → Assign **P3**

## Cautions
- **Order precedence**: Higher-priority conditions (a+b+c) override lower ones (d+e+f)
- **No standalone urgency**: f (urgent request) alone does not trigger P0/P1 unless paired with a/d
- **Default strictness**: P3 is applied only when all conditions are explicitly false
- **Sender role**: Executive status (e) only affects Condition 2 evaluation
- **Workaround status**: c being false (workaround available) reduces priority from P0 to P1 in Condition 1

Current observations and environment feedback always override this skill.