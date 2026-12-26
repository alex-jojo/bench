# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency using a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
1. **P0**: Assign if **service failure (a)** and **business impact (b)** are both true.
2. **P1**: Assign if **deadline (d)** and **urgent request (f)** are both true (unless overridden by P0).
3. **P2**: Assign if **executive sender (e)** is true, or **business impact (b)** with **no workaround (c)**, or **deadline (d)** with **urgent request (f)** (unless overridden by P0/P1).
4. **P3**: Default priority if none of the above conditions are met.

## Retrieved Lessons
- **email-priority-hierarchical-evaluation**: P0 is triggered when both service failure (a) and business impact (b) are true, regardless of other factors.
- **MX-mx06-h04**: If a deadline (d) and urgent request (f) are present but service failure (a) is false, P1 may be overridden by P2 if business impact (b) is true.
- **MX-mx06-h10**: When service failure (a), deadline (d), and urgent request (f) are all true, P0 is assigned even if the customer’s business is unaffected (b is false).

## Execution Checklist
1. **Check for P0**: Confirm if **service failure (a)** and **business impact (b)** are both true. If yes, assign **P0**.
2. **Check for P1**: If P0 is false, confirm if **deadline (d)** and **urgent request (f)** are both true. If yes, assign **P1**.
3. **Check for P2**: If P0/P1 are false, confirm if **executive sender (e)** is true, or **business impact (b)** with **no workaround (c)**, or **deadline (d)** with **urgent request (f)**. If yes, assign **P2**.
4. **Default to P3**: If none of the above conditions are met, assign **P3**.

## Cautions
- Conditions must be evaluated in strict order; earlier matches override later ones.
- Workaround availability (c) affects P2 evaluation but does not influence P0/P1.
- Executive sender (e) and urgent request (f) combinations may trigger P2 but do not override P0/P1.
- Always verify if the email explicitly states urgency (f) or deadline (d) to avoid misclassification.

Current observations and environment feedback always override this skill.