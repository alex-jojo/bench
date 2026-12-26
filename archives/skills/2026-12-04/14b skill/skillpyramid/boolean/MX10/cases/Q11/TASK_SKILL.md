# Email Priority Classifier

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating three ordered conditions: service failure + business impact + workaround status, then deadline + executive sender + urgent request, with P3 as the fallback.

## Possible Strategies
1. Check if service failure (a) and business impact (b) are both true. If no workaround (c) is available, assign P0. If workaround exists, assign P1.
2. If a+b are not both true, check if deadline (d) is paired with executive sender (e) or urgent request (f). Assign P1 if d+e or d+f, or P0 if a+d/e/f.
3. If all conditions are false, assign P3.

## Retrieved Lessons
- **Hierarchical-Email-Priority-Framework**: Condition hierarchy (a+b+c > d+e+f > default P3) with explicit priority mappings.
- **MX-mx10-h20**: Urgent action detection (f) and deadline (d) imply higher urgency when paired.
- **MX-mx10-h01**: Service failure (a) and business impact (b) override other conditions when true.

## Execution Checklist
1. **Verify service failure (a)**: Check if email reports service failure.
2. **Check business impact (b)**: Confirm if customer's work is affected.
3. **Assess workaround availability (c)**: Determine if workaround is available.
4. **Evaluate deadline (d)**: Look for stated deadline in email.
5. **Identify sender role (e)**: Check if sender is an executive.
6. **Detect urgent request (f)**: Look for explicit urgency markers.
7. **Apply condition hierarchy**:
   - If a and b are true, assign P0 if c is true, else P1.
   - If a is true but b is false, check if d and f are true (assign P1).
   - If all conditions are false, assign P3.

## Cautions
- **Order precedence**: Higher-priority conditions (a+b+c) override lower ones (d+e+f).
- **No standalone urgency**: f (urgent request) alone does not trigger P0/P1 unless paired with a/d.
- **Default strictness**: P3 is applied only when all conditions are explicitly false.
- **Misclassification risk**: Overlap between conditions (e.g., a true but b false) may lead to unexpected defaults.

Current observations and environment feedback always override this skill.