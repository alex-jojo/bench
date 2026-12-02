# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by evaluating conditions in a strict hierarchical order: executive override > urgency > critical failure > deadline > workaround > default.

## Possible Strategies
1. Check if sender is an executive (e) → P0 if true
2. Check if urgent request (f) is made with a, b, or d → P0 if true
3. Check for critical failure (a + b + c) → P0 if true
4. Check for deadline (d) → P1 if true
5. Check for workaround availability (c) → P2 if true
6. Default to P3 if none apply

## Retrieved Lessons
- **Hierarchical-Email-Priority-Evaluation-Framework**: Conditions must be evaluated in strict order with higher-priority conditions overriding lower ones.
- **MX-mx01-h04**: A deadline (d) alone is insufficient for P2 without urgency (f) or executive sender (e).
- **MX-mx01-h03**: Urgency (f) combined with business impact (b) and deadline (d) justifies P0.

## Execution Checklist
1. [Check] Is the sender an executive? (e)
   - If true → Assign P0 immediately
2. [Check] Does the email contain an explicit urgent request (f)?
   - If true and paired with a, b, or d → Assign P0
   - If true but no a/b/d → Assign P2
3. [Check] Are a (service failure), b (business impact), and c (no workaround) all true?
   - If true → Assign P0
4. [Check] Is there a stated deadline (d)?
   - If true → Assign P1
5. [Check] Is there a workaround available (c)?
   - If true → Assign P2
6. [Default] If none apply → Assign P3

## Cautions
- Strict evaluation order must be maintained: e > f > (a+b+c) > d > c > default
- Executive sender (e) and urgency (f) override all other conditions
- Deadlines (d) alone are insufficient for P1 without higher-priority conditions
- Workaround availability (c) only applies when no higher conditions are met

Current observations and environment feedback always override this skill.