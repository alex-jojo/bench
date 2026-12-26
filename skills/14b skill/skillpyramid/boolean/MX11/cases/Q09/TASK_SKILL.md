# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine the priority level (P0-P3) for an email based on predefined conditions in a specific order of evaluation.

## Possible Strategies
Evaluate conditions in strict sequence:
1. Check if all of (a: service failure, b: business impact, c: no workaround) are true → assign P0
2. If not, check if (d: deadline AND e: executive sender) is true → assign P1
3. If not, check if f: urgent request is true → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic** provides the condition order and mapping: P0 > P1 > P2 > P3
- **MX-mx11-h11** confirms that executive sender (e) is critical for higher priority assignment
- **MX-mx11-h03** validates that business impact (b) and workaround status (c) are key factors for P1
- **MX-mx11-h06** clarifies that service failure + business impact + no workaround (a+b+c) must all be true for P0
- **MX-mx11-h15** suggests that deadline (d) and no workaround (c) might trigger P0 under specific circumstances

## Execution Checklist
1. **Check for P0 condition**:
   - Confirm service failure (a: true)
   - Confirm business impact (b: true)
   - Confirm no workaround available (c: true)
   - If all true → assign P0

2. **Check for P1 condition**:
   - Confirm deadline exists (d: true)
   - Confirm sender is executive (e: true)
   - If both true → assign P1

3. **Check for P2 condition**:
   - Confirm urgent request (f: true)
   - If true → assign P2

4. **Default to P3** if none of the above conditions are met

## Cautions
- Must strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Ensure accurate interpretation of deadlines (d): stated deadline counts regardless of proximity
- Distinguish between executive sender (e) and regular users
- "Follow the usual schedule" explicitly negates urgent request (f: false)
- Workaround availability (c) must be explicitly confirmed (not assumed)

Current observations and environment feedback always override this skill.