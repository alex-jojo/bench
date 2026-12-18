# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) by evaluating conditions in sequence to determine the most urgent email classification.

## Possible Strategies
1. **Check for service failure (a)**: If true, assign **P0** (highest priority).
2. **Check for business impact (b) and no workaround (c), or deadline (d)**: If true, assign **P1**.
3. **Check for executive sender (e) or urgent request (f)**: If true, assign **P2**.
4. **Default**: If all conditions are false, assign **P3** (lowest priority).

## Retrieved Lessons
- **Condition Order**: Evaluate conditions in strict order (a → b/c/d → e/f). No condition overrides a higher-priority condition that was already true.
- **Service Failure (a)**: A service failure alone (regardless of business impact or workaround) triggers **P0**.
- **Urgency (f)**: Urgent requests are only considered if prior conditions (a, b/c/d) are false.
- **Deadline (d)**: Deadlines are only considered if prior conditions (a, b/c) are false.

## Execution Checklist
- **Check for service failure (a)**: The email reports a service failure. ✅ **True**
- **Check for business impact (b) or no workaround (c)**: The customer's business is unaffected (b = false), and a workaround is available (c = false). ❌ **False**
- **Check for deadline (d)**: No deadline is stated. ❌ **False**
- **Check for executive sender (e) or urgent request (f)**: Sender is a Project Specialist (e = false), but the email explicitly requests urgent action (f = true). ✅ **True** (but only applies if prior conditions are false)
- **Default**: No conditions are met. ❌ **False**

## Cautions
- **Condition Order**: Always prioritize **a** (service failure) over other conditions. Even if **f** (urgent request) is true, it does not override **a**.
- **Urgency (f)**: Urgent requests are only relevant if **a**, **b**, or **c** are false.
- **Deadline (d)**: Deadlines are only relevant if **a**, **b**, or **c** are false.

Current observations and environment feedback always override this skill.