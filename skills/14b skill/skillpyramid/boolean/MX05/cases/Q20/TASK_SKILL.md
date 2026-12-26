# Email Priority Evaluation by Conditions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a strict sequence of condition checks that override each other in fixed order.

## Possible Strategies
Evaluate conditions in this strict hierarchy:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if (deadline (d) AND executive sender (e)) OR (deadline (d) AND urgent request (f)) → assign P1
3. If not, check if urgent request (f) is true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **Priority-Evaluation-By-Condition-Order**: Conditions must be evaluated in strict order with earlier conditions overriding later ones.
- **Hierarchical-Email-Priority-Evaluation**: Confirms the sequential evaluation approach where P0 conditions override P1, etc.
- **MX-mx05-h04**: Demonstrates that (d ∧ e) combination maps to P1 even without P0 conditions.
- **MX-mx05-h20**: Confirms that a ∧ b ∧ c is the only path to P0, regardless of other factors.

## Execution Checklist
1. **Check for P0**: 
   - Confirm if all of a (service failure), b (business impact), and c (no workaround) are true.
   - If true, assign P0 immediately.

2. **Check for P1**:
   - If P0 not met, evaluate if (d (deadline) AND e (executive sender)) OR (d (deadline) AND f (urgent request)) is true.
   - If true, assign P1.

3. **Check for P2**:
   - If P0 and P1 not met, check if f (urgent request) is true.
   - If true, assign P2.

4. **Default to P3**:
   - If none of the above conditions are met, assign P3.

## Cautions
- **Sender Role Ambiguity**: Verify if "Project Specialist" qualifies as an executive (condition e) based on organizational definitions.
- **Workaround Interpretation**: Clarify if "workaround available" definitively negates condition c (no workaround).
- **Deadline Scope**: Any stated deadline (even distant) triggers condition d, regardless of proximity.
- **Urgent Request Definition**: A direct request for "immediate action" (like "act immediately") satisfies f, while requests to "follow the usual schedule" negate f.

Current observations and environment feedback always override this skill.