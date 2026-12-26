# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, workaround availability, deadlines, executive senders, and urgent requests using ordered conditions.

## Possible Strategies
1. Check for service failure (a) - P0 if true
2. Check for customer impact (b) or no workaround (c) - P1 if true
3. Check for deadline (d), executive (e), or urgent request (f) - P2 if true
4. Default to P3 if none apply

## Retrieved Lessons
- Service failure (a) triggers P0 regardless of other factors
- Executive senders (e) and deadlines (d) are secondary conditions
- Customer impact (b) and workaround (c) are tertiary conditions
- Urgent requests (f) override usual schedules but not P0

## Execution Checklist
- Check if service failure (a) is reported
- If not, check if customer impact (b) or no workaround (c) exists
- If not, check for deadline (d), executive (e), or urgent request (f)
- Default to P3 if none of the above conditions are met

## Cautions
- Service failure (a) takes precedence over all other conditions
- Executive senders (e) and deadlines (d) are only evaluated if a is false
- Urgent requests (f) do not override P0 if service failure (a) is present
- Always verify condition order precedence as defined in the task structure

Current observations and environment feedback always override this skill.