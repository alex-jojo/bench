# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determine email priority (P0-P3) by evaluating service failure, business impact, urgent requests, deadlines, and executive involvement according to organizational policy.

## Possible Strategies
1. Check for explicit urgent request (f) - "This is urgent. Please act immediately"
2. Evaluate deadline (d) or executive sender (e) if no urgent request
3. Assess service failure (a), business impact (b), or no workaround (c) if prior conditions fail
4. Default to P3 if no conditions apply

## Retrieved Lessons
- Use condition-evaluation-priority for core condition ordering and mapping
- No workaround (c) is a critical condition when other urgent factors are absent
- Business impact (b) with urgent request (f) combination requires P0 priority
- Service failure (a) cases should trigger shared evaluation process
- Policy enforcement must maintain strict condition evaluation order

## Execution Checklist
- Check if sender explicitly requests urgent action: "This is urgent. Please act immediately" → **Yes (f=true)**
- Verify deadline existence: "delivery must be completed by 09:00 on November 10" → **Yes (d=true)**
- Confirm executive sender: "Project Specialist" role → **No (e=false)**
- Check service failure: "internal processing service is running normally" → **No (a=false)**
- Assess business impact: "customer's work is blocked" → **Yes (b=true)**
- Identify workaround availability: "no workaround available" → **Yes (c=true)**

## Cautions
- Strictly follow condition evaluation order (f > d/e > a/b/c)
- Avoid assuming executive status from role titles
- Verify explicit urgency wording rather than inferred urgency
- Deadline (d) is secondary to explicit urgent request (f)
- Business impact (b) and no workaround (c) are tertiary conditions

Current observations and environment feedback always override this skill.