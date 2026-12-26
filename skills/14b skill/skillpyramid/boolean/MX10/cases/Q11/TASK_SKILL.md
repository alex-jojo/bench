# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured condition hierarchy based on organizational policy.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for critical failure + impact + deadline (P0)
2. Check for executive sender or deadline (P1)
3. Check for urgent request or no workaround (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic**: Provides the core three-stage condition hierarchy for priority assignment.
- **MX-mx10-h02**: Demonstrates how explicit urgency (f) and deadlines (d) interact, even when service failure (a) is present.
- **MX-mx10-h04**: Confirms that executive sender (e) + deadline (d) combination triggers P1, and that service failure (a) alone is insufficient without business impact (b).

## Execution Checklist
1. **Check Condition 1 (P0)**: 
   - Does the email report service failure (a) AND customer impact (b) AND a deadline (d)? 
   - If true, assign P0.
2. **Check Condition 2 (P1)**: 
   - Is the sender an executive (e) OR is there a stated deadline (d)?
   - If true, assign P1.
3. **Check Condition 3 (P2)**: 
   - Does the sender explicitly request urgent action (f) OR is there no workaround (c)?
   - If true, assign P2.
4. **Default (P3)**: 
   - If none of the above conditions are met, assign P3.

## Cautions
- Always follow strict condition evaluation order (P0 → P1 → P2 → P3).
- A deadline (d) alone may trigger P1 or P0 depending on context.
- Urgent requests (f) only apply if higher-stage conditions are false.
- Explicitly verify sender role (e) - "Project Specialist" does not qualify as executive.

Current observations and environment feedback always override this skill.