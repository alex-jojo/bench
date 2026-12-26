# Email Priority Evaluation Logic

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) using a structured condition hierarchy based on organizational policy.

## Possible Strategies
Evaluate conditions in sequence: 
1. Check for service failure + business impact + deadline (P0)
2. Check for executive sender + deadline (P1)
3. Check for urgent request or no workaround (P2)
4. Default to P3 if none apply

## Retrieved Lessons
- From "email-priority-evaluation-logic": Conditions must be evaluated in strict order, with earlier conditions overriding later ones.
- From "MX-mx10-h02": Executive sender combined with deadline triggers P1 even without service failure.
- From "MX-mx10-h20": Deadline and workaround availability determine P1, while explicit urgency (f) only applies if higher conditions fail.

## Execution Checklist
1. Check if email reports service failure (a) AND customer business affected (b) AND deadline stated (d). If true → **P0**
2. If not, check if sender is executive (e) AND deadline stated (d). If true → **P1**
3. If not, check if sender requests urgent action (f) OR no workaround available (c). If true → **P2**
4. If none apply → **P3**

## Cautions
- Condition order is critical - lower priority conditions must not override earlier ones
- A deadline (d) alone can trigger P1 if combined with executive sender (e)
- Explicit urgency request (f) only applies when higher conditions fail
- No assumptions about deadline immediacy - any stated deadline counts

Current observations and environment feedback always override this skill.