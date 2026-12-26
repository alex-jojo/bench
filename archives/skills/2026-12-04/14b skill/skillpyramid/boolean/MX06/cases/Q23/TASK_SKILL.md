# Email Priority Hierarchical Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email urgency by applying a strict hierarchical evaluation of six factual conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) to assign the correct priority (P0-P3).

## Possible Strategies
Evaluate conditions in strict order: 
1. **P0**: Assign if **service failure (a)** and **business impact (b)** are both true (regardless of other factors)
2. **P1**: Assign if **deadline (d)** and **urgent request (f)** are both true, unless overridden by P0
3. **P2**: Assign if **executive sender (e)** is true, or **business impact (b)** with **no workaround (c)**, or **deadline (d)** with **urgent request (f)**, unless overridden by P0/P1
4. **P3**: Default priority if none of the above conditions are met

## Retrieved Lessons
- From **email-priority-hierarchical-evaluation**: The condition hierarchy framework where P0 > P1 > P2 > P3
- From **MX-mx06-h10**: When service failure (a), deadline (d), and urgent request (f) are all true, P0 is assigned even if business impact (b) is false
- From **MX-mx06-h04**: Validate that service failure (a) and business impact (b) are both true for P0, and that deadline (d) and urgent request (f) are both true for P1

## Execution Checklist
1. Check if **a (service failure)** and **b (business impact)** are both true → assign **P0**
2. If not, check if **d (deadline)** and **f (urgent request)** are both true → assign **P1**
3. If not, check if **e (executive sender)** is true, or **b (business impact)** with **c (no workaround)**, or **d (deadline)** with **f (urgent request)** → assign **P2**
4. If none apply, assign **P3**

## Cautions
- Conditions are evaluated in strict order; earlier matches override later ones
- Executive status (e) and urgent request (f) combinations may trigger P2 but do not override P0/P1
- Workaround availability (c) affects the evaluation of **b (business impact)** for P2
- Deadline proximity alone does not override condition hierarchy
- Sender role (executive) only triggers P2 if no higher conditions match

Current observations and environment feedback always override this skill.