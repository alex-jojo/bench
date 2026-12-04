# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) using a hierarchical condition evaluation framework based on service status, business impact, sender role, and urgency requests.

## Possible Strategies
Evaluate conditions in strict sequence: 
1. Check for service failure + business impact + no workaround (P0)
2. Check for deadline + executive sender (P1)
3. Check for executive sender + explicit urgency request (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- From mx-email-priority-framework: P0 requires a+b+c, P1 requires d+e, P2 requires e+f
- From MX-mx12-h06: Service failure + business impact + no workaround triggers P0 immediately
- From MX-mx12-h15: Executive urgency request (e+f) without other conditions may still default to P3 depending on policy

## Execution Checklist
1. Check if a (service failure) is true
   - If true, check if b (business impact) and c (no workaround) are also true
   - If all three are true, assign P0
2. If P0 not triggered, check if d (deadline) is true and e (executive sender) is true
   - If both true, assign P1
3. If P1 not triggered, check if e (executive sender) is true and f (urgent request) is explicitly made
   - If both true, assign P2
4. If none of the above conditions are met, assign P3

## Cautions
- Must strictly follow condition evaluation order (P0 > P1 > P2 > P3)
- Ensure all six facts (a-f) are used exactly once across conditions
- Urgency requests (f) only elevate priority when paired with executive sender (e)
- Deadlines (d) alone do not trigger P1 unless paired with executive sender (e)
- Workaround availability (¬c) reduces urgency even with business impact (b) or urgency requests (f)

Current observations and environment feedback always override this skill.