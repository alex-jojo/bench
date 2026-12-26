# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email urgency (P0-P3) using a hierarchical evaluation of service failures, business impact, deadlines, and sender role.

## Possible Strategies
Evaluate conditions in strict order: service failure (P0) > business impact + deadline (P1) > executive/urgent request (P2) > default to P3.

## Retrieved Lessons
- Hierarchical condition evaluation requires strict ordering (P0 > P1 > P2 > P3)
- Deadline/customer impact combinations (b+d) trigger P1
- Workaround availability (c) only matters when paired with other conditions
- Executive sender (e) alone does not override higher conditions

## Execution Checklist
1. Check for P0: Is there a service failure (a), business impact (b), and no workaround (c)?  
   - In this case: a=false (service normal), b=false (no impact), c=true → P0 not triggered

2. Check for P1: Is there (f+deadline) or (b+deadline)?  
   - f=false (no urgency request), d=false (no deadline), b=false → P1 not triggered

3. Check for P2: Is sender an executive (e) or deadline stated (d)?  
   - e=false (Project Specialist), d=false → P2 not triggered

4. Default to P3: None of the above conditions apply → Assign P3

## Cautions
- Requires explicit fact matching from email content
- Assumes standard deadline phrasing ("deadline", "by", "before")
- Executive role must be explicitly stated (not inferred from title)
- Urgency requests must be explicitly worded ("urgent", "immediate")

Current observations and environment feedback always override this skill.