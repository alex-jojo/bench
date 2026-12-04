# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority levels (P0-P3) based on six predefined conditions (service failure, business impact, workaround availability, deadline, executive sender, urgent request) following a strict evaluation hierarchy.

## Possible Strategies
Evaluate conditions in the following order:
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → P0
2. If not, check if deadline (d) and executive sender (e) are both true → P0
3. If not, check if urgent request (f) is true → P2
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- From `email-priority-condition-evaluation`: Conditions must be evaluated in strict sequence with P3 as the fallback.
- From `MX-mx02-h10`: Deadline (d) and urgent request (f) together override other conditions for P0.
- From `MX-mx02-h20`: Urgent request (f) or no workaround (c) should trigger P2 unless higher conditions apply.

## Execution Checklist
1. **Check Condition 1 (a AND b AND c):**
   - Service failure (a): Confirmed in email ("internal processing service has failed")
   - Business impact (b): Confirmed ("customer has confirmed that their work is blocked")
   - No workaround (c): Confirmed ("no workaround available")
   - **Result:** All true → Assign P0 immediately

2. **If Condition 1 is false:**
   - Check Condition 2 (d AND e):
     - Deadline (d): Confirmed ("delivery must be completed by 09:00 on November 10")
     - Executive sender (e): False (sender is a Project Specialist, not an executive)
     - **Result:** Condition 2 false

3. **If Condition 2 is false:**
   - Check Condition 3 (f):
     - Urgent request (f): False ("Please follow up on the usual schedule" explicitly negates urgency)
     - **Result:** Condition 3 false

4. **Default to P3:**
   - Not applicable, as Condition 1 was true

## Cautions
- Strictly follow condition evaluation order; higher conditions override lower ones
- "Usual schedule" explicitly negates urgent request (f) regardless of deadlines
- Sender role must be explicitly executive for condition e
- No workaround (c) alone does not trigger P0 without service failure (a) and business impact (b)

Current observations and environment feedback always override this skill.