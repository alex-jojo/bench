# Hierarchical Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically determine the priority of an email by evaluating a predefined hierarchy of conditions (a-f) and a default priority level (P3).

## Possible Strategies
1. Check if the email reports a service failure (a). If true, assign P0.
2. Else, check if the customer's business is affected (b). If true, assign P1.
3. Else, check if no workaround is available (c). If true, assign P2.
4. Else, check if there's a stated deadline (d). If true, assign P1.
5. Else, check if the sender is an executive (e). If true, assign P1.
6. Else, check if the sender explicitly asks for urgent action (f). If true, assign P0.
7. Default: Assign P3 if none of the conditions are met.

## Retrieved Lessons
- **hierarchical-priority-assessment**: Provides a structured workflow for evaluating conditions in order (a → b → c → d → e → f).
- **MX-mx05-h07**: Emphasizes the importance of evaluating conditions in the specified sequence.
- **MX-mx05-h06**: Highlights that "no workaround available" (c) takes precedence over other conditions when explicitly stated.

## Execution Checklist
- **Check condition a (service failure)**: The email states "internal processing service has failed" → **true**.
- **Check condition b (customer's business affected)**: The customer confirms their work is unaffected → **false**.
- **Check condition c (no workaround available)**: A workaround is available → **false**.
- **Check condition d (deadline)**: No deadline is agreed upon → **false**.
- **Check condition e (executive sender)**: Sender is an executive → **true**.
- **Check condition f (urgent request)**: Request to follow the usual schedule → **false**.

**Assign priority based on first true condition**: Since condition a is true, assign **P0**.

## Cautions
- Ensure conditions are evaluated in the exact order (a → b → c → d → e → f).
- The default (P3) applies only when none of the conditions are met.
- Executive involvement (e) and urgent requests (f) may override lower-priority conditions in specific contexts.
- Current observations and environment feedback always override this skill.