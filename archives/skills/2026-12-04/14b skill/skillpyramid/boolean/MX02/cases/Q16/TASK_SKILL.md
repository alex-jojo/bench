# Email Priority Condition Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate six predefined email conditions in a specific order to assign a priority level (P0-P3) based on organizational rules.

## Possible Strategies
1. Check if service failure (a) and business impact (b) with no workaround (c) → P0
2. Check if deadline (d) and urgent request (f) → P0
3. Check if executive sender (e) and urgent request (f) → P0
4. Default to P3 if all conditions fail

## Retrieved Lessons
- **email-priority-condition-evaluation**: Structured condition evaluation for priority determination
- **email-priority-evaluation-framework**: Hierarchical rule-based approach for priority assignment
- **MX-mx02-h10**: Urgency indicators and service status checks
- **MX-mx02-h20**: Urgent request (f) or no workaround (c) should trigger P2 unless higher conditions are met

## Execution Checklist
1. **Check condition a AND b AND NOT c** (service failure, business impact, workaround available) → P0
   - a: Service failure? (False) - "internal processing service is running normally"
   - b: Business impact? (True) - "customer has confirmed that their work is blocked"
   - c: No workaround? (False) - "workaround is available"
   - Result: False

2. **Check condition d AND f** (deadline and urgent request) → P0
   - d: Deadline stated? (False) - "We have not agreed on a delivery date or completion deadline"
   - f: Urgent request? (True) - "This is urgent. Please act immediately"
   - Result: False

3. **Check condition e AND f** (executive sender and urgent request) → P0
   - e: Executive sender? (False) - "Project Specialist" is not an executive
   - f: Urgent request? (True)
   - Result: False

4. **Default to P3** if all conditions fail
   - All three conditions are false, so default to P3

## Cautions
- Must strictly follow condition evaluation order; default P3 only when all conditions explicitly fail.
- Avoid assuming condition mappings not defined in the task structure.
- If urgent request (f) is true but higher conditions are not met, consider P2 as per MX-mx02-h20, but the framework's conditions may override this.

Current observations and environment feedback always override this skill.