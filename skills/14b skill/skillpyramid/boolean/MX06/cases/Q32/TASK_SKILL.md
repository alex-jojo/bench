# Email Priority Evaluation Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for service-related emails based on a structured evaluation of conditions in sequence, incorporating executive sender (e) and urgency (f) as modifiers within the hierarchy.

## Possible Strategies
Evaluate email content against a three-step condition hierarchy:
1. **Primary Condition 1**: If (a AND b) is true → Assign **P0** (highest priority).
2. **Primary Condition 2**: If (c AND d) is true → Assign **P1**.
3. **Primary Condition 3**: If (d OR f) is true → Assign **P2**.
4. **Default**: If none apply → Assign **P3** (lowest priority).

Executive sender (e) and urgency (f) modify evaluations but do not override the primary condition hierarchy.

## Retrieved Lessons
- **hierarchical-priority-evaluation-framework**: Three-step condition hierarchy with executive/urgency modifiers.
- **priority-assignment-framework**: Hierarchical rule evaluation for urgency levels.
- **MX-mx06-h15**: Keywords related to priority assignment (urgent, workaround, customer impact).

## Execution Checklist
1. **Check for Service Failure + Business Impact**: 
   - If the email reports a service failure (a) and the customer's business is affected (b), assign **P0**.
   - Example: "Our technical team has confirmed that the internal processing service is running normally." → a is false.

2. **Check for Workaround Unavailability + Deadline**:
   - If no workaround is available (c) and a deadline is stated (d), assign **P1**.
   - Example: "We have verified that a workaround is available for this request." → c is false.

3. **Check for Deadline or Urgent Request**:
   - If a deadline is stated (d) or the sender explicitly asks for urgent action (f), assign **P2**.
   - Example: "Both parties have agreed that delivery must be completed by 09:00 on November 10. This is urgent. Please act immediately." → d and f are both true.

4. **Default to P3**:
   - If none of the above conditions are met, assign **P3**.

## Cautions
- Ensure conditions are evaluated in strict order; avoid assuming command availability for classification tasks.
- Executive sender (e) and urgency (f) modify but do not override the primary condition hierarchy.
- Default to P3 only when no conditions are met.

Current observations and environment feedback always override this skill.