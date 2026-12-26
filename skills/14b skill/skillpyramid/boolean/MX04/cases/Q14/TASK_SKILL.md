# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on predefined conditions related to service failures, business impact, workarounds, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check if all three conditions (service failure + business impact + no workaround) are true → assign P0
2. If not, check if any of (deadline, executive sender, or urgent request) are true → assign P1
3. If none of the above conditions are met → assign default P3

## Retrieved Lessons
- **MX-mx04-h06** confirms that a combination of service failure (a), business impact (b), and no workaround (c) triggers P0 priority, even without a deadline or executive sender.
- **mx-priority-evaluation-framework** establishes a strict evaluation hierarchy: P0 > P1 > P3, with conditions evaluated in sequence.
- **MX-mx04-h04** clarifies that an explicit urgency request (f) can trigger P1 even without a deadline (d) or executive sender (e).

## Execution Checklist
1. Parse email content for the presence of:
   - Service failure (a): "internal processing service is running normally" → **false**
   - Business impact (b): "customer's work is blocked" → **true**
   - No workaround (c): "no workaround available" → **true**
   - Deadline (d): "no delivery date or completion deadline" → **false**
   - Executive sender (e): "Project Specialist" (non-executive) → **false**
   - Urgent request (f): "This is urgent. Please act immediately" → **true**
2. Evaluate conditions in sequence:
   - Check if (a AND b AND c) → **false** (a is false)
   - Check if (d OR e OR f) → **true** (f is true)
3. Assign priority based on first-matching condition:
   - P1 (urgent request) applies

## Cautions
- Ensure explicit urgency requests (f) override usual schedules even without deadlines.
- Verify sender roles to avoid misclassifying non-executives as e=TRUE.
- The absence of a service failure (a) prevents P0 classification even with business impact and urgency.

Current observations and environment feedback always override this skill.