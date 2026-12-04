# Email Priority Conditional Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a structured condition evaluation hierarchy for email triage.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check if service failure (a), business impact (b), and no workaround (c) are all true (P0)
2. Check if deadline (d) and executive sender (e) are true (P1)
3. Check if executive sender (e) and urgent request (f) are true (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- From mx-email-priority-framework: P0 requires a+b+c, P1 requires d+e, P2 requires e+f, and conditions must be evaluated in strict sequence
- From MX-mx12-h06: Service failure + business impact + no workaround triggers P0 immediately
- From MX-mx12-h02: Deadlines (d) are strong indicators for P1 unless overridden by higher conditions

## Execution Checklist
1. Verify if a (service failure), b (business impact), and c (no workaround) are all true:
   - If true → Assign P0
2. If not, check if d (deadline) and e (executive sender) are both true:
   - If true → Assign P1
3. If not, check if e (executive sender) and f (urgent request) are both true:
   - If true → Assign P2
4. If none of the above conditions are met → Assign P3 by default

## Cautions
- Strictly follow condition evaluation order; higher conditions override lower ones
- Workaround availability (c) negates P0 eligibility even with a and b
- Deadline (d) alone does not trigger P1 unless paired with executive sender (e)
- Urgency request (f) only elevates priority to P2 when paired with executive sender (e)

Current observations and environment feedback always override this skill.