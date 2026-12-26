# Email Priority Evaluation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify service-related emails into priority levels (P0-P3) using a hierarchical condition evaluation framework.

## Possible Strategies
1. Evaluate conditions in strict sequence: 
   - First check for service failure + business impact (P0)
   - Then check for workaround unavailability + deadline (P1)
   - Next check for deadline or explicit urgency request (P2)
   - Default to P3 if none apply

## Retrieved Lessons
- From `hierarchical-priority-evaluation-framework`: Conditions must be evaluated in strict sequence with executive sender (e) and urgency (f) as modifiers but not overriding the hierarchy.
- From `MX-mx06-h20`: A service failure alone (a=true) does not trigger P0 unless business impact (b=true) is also present.
- From `priority-assignment-framework`: Executive sender (e) may elevate urgency in specific contexts but does not override the primary condition hierarchy.

## Execution Checklist
1. **Check Condition 1 (P0):** 
   - Does the email report a service failure (a=true) AND is the customer's business affected (b=true)?
   - If true, assign P0 and stop evaluation.

2. **Check Condition 2 (P1):** 
   - Is there no workaround available (c=true) AND is there a stated deadline (d=true)?
   - If true, assign P1 and stop evaluation.

3. **Check Condition 3 (P2):** 
   - Is there a stated deadline (d=true) OR does the sender explicitly request urgent action (f=true)?
   - If true, assign P2 and stop evaluation.

4. **Default to P3:** 
   - If none of the above conditions are met, assign P3.

## Cautions
- Requires precise parsing of email content for explicit urgency markers (f) and deadlines (d).
- Executive sender (e) may influence urgency interpretation but does not override the condition hierarchy.
- Default priority (P3) should only be used when no conditions are met, and requires confirmation with organizational policy if uncertain.

Current observations and environment feedback always override this skill.