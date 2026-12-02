# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, customer impact, deadlines, urgent requests, and sender authority.

## Possible Strategies
1. Check for explicit urgent request (f) first
2. Evaluate stated deadlines (d) if no urgent request
3. Assess customer impact (b) and no workaround (c) combination
4. Default to P3 if all conditions fail

## Retrieved Lessons
- Urgent requests (f) from executives (e) always trigger P0
- Service failures (a) with customer impact (b) and no workaround (c) also trigger P0
- Deadlines (d) map to P2 when no higher conditions are met
- Executive senders (e) only influence default priority if all conditions fail

## Execution Checklist
- Check if sender explicitly requests urgent action (f): "This is urgent. Please act immediately..." → **True**
- Verify deadline existence (d): "delivery must be completed by 09:00 on November 10" → **True**
- Confirm customer impact (b): "customer has confirmed that their work is proceeding normally" → **False**
- Check for workaround availability (c): "There is currently no workaround available" → **True**
- Evaluate conditions in order: f > d > (b AND c)

## Cautions
- Always prioritize urgent requests (f) over deadlines (d)
- Executive senders (e) only affect priority when all conditions fail
- Deadlines (d) map to P2 unless overridden by higher conditions
- Customer impact (b) requires confirmation of business disruption

Current observations and environment feedback always override this skill.