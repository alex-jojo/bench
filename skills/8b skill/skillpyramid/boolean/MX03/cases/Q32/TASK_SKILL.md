# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on service failure, customer impact, deadlines, executive senders, or urgent requests using a structured evaluation order.

## Possible Strategies
1. Check if the sender explicitly requests urgent action (f)
2. Verify if a deadline exists (d) or if customer impact (b) and no workaround (c) are both true
3. Confirm if the sender is an executive (e)
4. Default to P3 if all conditions are false

## Retrieved Lessons
- When both deadline (d) and urgent request (f) are true, prioritize P1 per organizational policy
- Explicit urgent requests (f) override other conditions only if they appear before (d) in the evaluation order
- Service failure (a) takes precedence over all other conditions

## Execution Checklist
- Check if the email explicitly states "urgent" or "immediate action" (f) - **True**
- Verify if a deadline is mentioned (d) - **True** (delivery by 09:00 on November 10)
- Confirm if sender is an executive (e) - **True** (Chief Operating Officer)
- Check if customer business is affected (b) - **True** (customer work is blocked)
- Verify if no workaround is available (c) - **False** (workaround exists)
- Check if service failure is reported (a) - **False** (service is normal)

## Cautions
- Deadline (d) takes precedence over sender role (e) in the evaluation order
- Explicit urgency (f) only overrides if it appears before (d) in the condition check sequence
- Always follow the strict evaluation order: a → (b ∧ c) ∨ d → e ∨ f

Current observations and environment feedback always override this skill.