# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Determines email priority (P0-P3) based on service failure, customer impact, deadline, executive sender, and urgent request conditions using standardized evaluation logic.

## Possible Strategies
1. Check if the sender explicitly requests urgent action (f)
2. Check for stated deadline (d) and executive sender (e)
3. Check if customer business is affected (b)
4. Default to service failure (a) if none apply

## Retrieved Lessons
- Uses standardized condition-evaluation logic from condition-evaluation-logic
- Prioritizes urgent requests (f) over deadlines (d) and business impact (b)
- Maintains strict condition evaluation order as defined in condition-evaluation-logic

## Execution Checklist
- Check if sender explicitly requests urgent action (f): **Yes** ("This is urgent. Please act immediately")
- Check if deadline (d) and executive (e) conditions apply: **No deadline stated**
- Check if customer business is affected (b): **Yes** ("customer has confirmed that their work is blocked")
- Default to service failure (a): **No service failure reported**

## Cautions
- Assumes condition order precedence as defined in condition-evaluation-logic
- Requires complete email content for accurate assessment
- Urgent requests (f) override deadlines (d) and business impact (b) when true

Current observations and environment feedback always override this skill.