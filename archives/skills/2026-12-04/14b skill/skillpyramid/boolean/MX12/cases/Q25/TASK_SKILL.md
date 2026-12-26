# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email content against a hierarchical priority framework (P0 > P1 > P2 > P3) based on service status, business impact, deadlines, sender role, and urgency requests.

## Possible Strategies
1. Check for P0: Service failure (a), business impact (b), and no workaround (c) all true
2. Check for P1: Deadline (d) stated AND executive sender (e)
3. Check for P2: Executive sender (e) AND explicit urgency request (f)
4. Default to P3 if none of the above conditions are met

## Retrieved Lessons
- From MX-mx12-h06: When a, b, and c are all explicitly stated (service failure, business impact, no workaround), P0 is triggered immediately regardless of other conditions
- From mx-email-priority-framework: Conditions must be evaluated in strict sequence with higher priorities overriding lower ones
- From MX-mx12-h05: Urgency requests (f) must be explicitly made and paired with executive status (e) to affect priority

## Execution Checklist
1. Identify if service failure (a), business impact (b), and no workaround (c) are all present
   - In this case: All three are explicitly stated in the email
2. If condition 1 is true, assign P0 immediately
   - This takes precedence over all other conditions
3. If condition 1 is false, check if deadline (d) is stated AND sender is executive (e)
   - In this case: Deadline is stated but sender is Project Specialist (not executive)
4. If condition 2 is true, assign P1
5. If condition 2 is false, check if sender is executive (e) AND explicit urgency request (f)
   - In this case: Sender is not executive and request to follow usual schedule (¬f)
6. If condition 3 is true, assign P2
7. If none of the above conditions are met, assign default P3

## Cautions
- Must strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Deadlines (d) alone do not trigger P1 unless paired with executive sender (e)
- Urgency requests (f) only affect priority when paired with executive status (e)
- Sender role must be explicitly executive (e) for higher priority conditions
- The presence of a deadline (d) does not override the P0 condition if a, b, and c are all true

Current observations and environment feedback always override this skill.