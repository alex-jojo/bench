# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failures, customer impact, deadlines, and urgent requests using organizational policy.

## Possible Strategies
1. Check for explicit urgent requests (f) first
2. Verify deadlines (d) if urgent request is absent
3. Evaluate customer impact (b) and no workaround (c) combination
4. Default to P3 if none of the above conditions apply

## Retrieved Lessons
- **Explicit urgent requests (f)** directly trigger P0 regardless of other factors
- **Deadlines (d)** map to P2 but are secondary to urgent requests
- **Customer impact (b) + no workaround (c)** combination triggers P0
- **Executive senders (e)** and **service failures (a)** are tertiary conditions
- **Condition order is critical**: urgent requests (f) > deadlines (d) > (b AND c)

## Execution Checklist
- Check if sender explicitly requests urgent/immediate action (f)
- If not, verify stated deadline existence (d)
- If neither, confirm customer impact (b) and no workaround (c)
- If all conditions are false, default to P3

## Cautions
- Always prioritize emails with explicit urgent requests (f) as they directly indicate immediate action required
- Verify all six facts (a-f) against the email content
- The presence of multiple true conditions does not override the priority determined by the first true condition in order
- Avoid assuming deadline priorities (d) override urgent requests (f)

Current observations and environment feedback always override this skill.