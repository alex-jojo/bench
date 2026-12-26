# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a structured evaluation of service impact, deadlines, and sender role.

## Possible Strategies
1. Check if service failure (a), business impact (b), and no workaround (c) are all true → assign P0
2. If not, check if deadline (d) exists with executive sender (e) or urgent request (f) → assign P1
3. If not, check if urgent request (f) is explicitly stated → assign P2
4. Default to P3 if none apply

## Retrieved Lessons
- **email-priority-evaluation-logic**: Conditions must be evaluated in strict sequence. Executive involvement (e) and deadlines (d) are critical for P1.
- **MX-mx11-h11**: Even with multiple conditions (a,b,c,d,f) met, non-executive senders (e=false) or non-imminent deadlines may result in P3.
- **MX-mx11-h06**: a+b+c combination overrides deadlines (d) and sender status (e/f) for P0.

## Execution Checklist
1. [Check] Is service failure (a) true? (Service is normal → false)
2. [Check] Is business impact (b) true? (Customer work blocked → true)
3. [Check] Is no workaround (c) true? (No workaround available → true)
4. [Evaluate] Does condition 1 (a+b+c) apply? (a=false → skip)
5. [Check] Is deadline (d) stated? (Delivery by 11/10 → true)
6. [Check] Is sender an executive (e)? (COO → true)
7. [Evaluate] Does condition 2 (d AND (e OR f)) apply? (d=true, e=true → condition 2 true → assign P1)
8. [Check] Is urgent request (f) explicitly stated? (Follow usual schedule → false)
9. [Finalize] Priority is P1 based on condition 2

## Cautions
- Strictly evaluate conditions in sequence; later conditions cannot override earlier matches
- "Follow usual schedule" explicitly negates urgent request (f) even with near deadlines
- Executive sender (e) is critical for P1 but not sufficient alone without deadline (d)
- Default to P3 only when all conditions fail

Current observations and environment feedback always override this skill.