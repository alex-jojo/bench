# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a hierarchical evaluation of service failure, business impact, and urgency indicators

## Possible Strategies
Evaluate conditions in strict order: 
1. Check for service failure + business impact + no workaround (a AND b AND c) → P0
2. Check for deadline OR executive sender OR urgent request (d OR e OR f) → P1
3. Default to P3 if none apply

## Retrieved Lessons
- From mx-priority-evaluation-framework: Conditions must be evaluated in strict sequence, with higher priority conditions overriding lower ones
- From MX-mx04-h06: P0 requires all three failure conditions (a, b, c) to be true simultaneously
- From MX-mx04-h15: When business impact (b) is false, even with service failure (a) and urgent request (f), priority defaults to P3

## Execution Checklist
1. Check if all three conditions (a = service failure, b = business impact, c = no workaround) are true
   - If true → assign P0
2. If not, check if any of (d = deadline, e = executive sender, f = urgent request) are true
   - If true → assign P1
3. If none of the above apply → assign default P3

## Cautions
- "Follow usual schedule" explicitly negates urgency request (f)
- Executive sender status (e) may override default conditions
- Conditions may require specific fact combinations not explicitly stated in the email
- The absence of a deadline (d) does not override the need for immediate action when a, b, c are true

Current observations and environment feedback always override this skill.