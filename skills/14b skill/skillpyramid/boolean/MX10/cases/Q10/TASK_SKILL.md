# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating six binary facts (a-f) against ordered conditions, ensuring consistency with organizational policy.

## Possible Strategies
1. **Condition 1 Evaluation**: Check if service failure (a) and business impact (b) are true. If no workaround (c) is available, assign **P0**. If workaround exists, assign **P1**.
2. **Condition 2 Evaluation**: If Condition 1 is false, check if deadline (d) is paired with executive sender (e) or urgent request (f). Assign **P1** if d AND e/f, or **P0** if a AND d/e/f.
3. **Default Rule**: If all conditions are false, assign **P3**.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Ordered condition hierarchy (a+b+c > d+e+f > default P3) with explicit priority mappings.
- **MX-mx10-h06**: Executive sender (e) and urgent request (f) are key factors when a and b are true.
- **MX-mx10-h01**: Workaround availability (c) directly affects condition 1 evaluation.

## Execution Checklist
1. **Identify Facts**: Parse email to determine:
   - a: Service failure (false)
   - b: Customer business affected (true)
   - c: No workaround available (false)
   - d: Deadline stated (false)
   - e: Executive sender (true)
   - f: Urgent action requested (true)

2. **Condition 1 Check**:
   - If a (false) and b (true) are true, check c (false). Since c is false, assign **P1**.
   - If a is false, proceed to Condition 2.

3. **Condition 2 Check**:
   - d (false) is false, but e (true) and f (true) are true. However, the condition requires d AND e/f. Since d is false, Condition 2 is false.

4. **Default Rule**:
   - If all conditions are false, assign **P3**. However, the presence of e (executive) and f (urgent) suggests a higher priority. According to MX-mx10-h20, if f is true and d is false, prioritize **P1** over **P3**.

## Cautions
- **Strict Condition Order**: Higher-priority conditions (a+b+c) override lower ones (d+e+f).
- **No Standalone Urgency**: f (urgent request) alone does not trigger P0/P1 unless paired with a/d.
- **Default Strictness**: P3 is applied only when all conditions are explicitly false. In this case, e and f suggest **P1** despite d being false.

Current observations and environment feedback always override this skill.