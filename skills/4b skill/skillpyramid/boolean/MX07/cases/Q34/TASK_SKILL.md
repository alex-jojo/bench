# Email Priority Determination

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Evaluate email priority using a structured condition-checking process based on service failure, customer impact, workaround availability, deadline, executive status, and urgent request.

## Possible Strategies
1. Check for service failure (a) first. If true, assign P0.
2. If no service failure, check if customer business is affected (b). If true, assign P1.
3. If neither a nor b, check if no workaround is available (c). If true, assign P2.
4. If none of a-c, check for a stated deadline (d). If true, assign P0.
5. If none of a-d, check if sender is an executive (e). If true, assign P2.
6. If none of a-e, check for an explicit urgent request (f). If true, assign P0.
7. If none of the above, default to P3.

## Retrieved Lessons
- **priority-determination**: Evaluates conditions in sequence, prioritizing service failure (a) over other factors.
- **MX-mx07-h05**: Standardized condition-checking process ensures strict order (a → b → c → d → e → f).
- **MX-mx07-h06**: Emphasizes that deadlines (d) and executive status (e) have priority over customer impact (b) when applicable.
- **MX-mx07-h09**: Highlights that service failure (a) overrides all other conditions except itself.
- **MX-mx07-h11**: Reinforces the sequence-based evaluation with clear guardrails for condition precedence.

## Execution Checklist
- **Check a (Service Failure)**: "Internal processing service has failed" → **True** → Assign **P0**.
- **Check b (Customer Impact)**: "Customer's work is blocked" → **True**, but **a is already true**, so **P0** remains.
- **Check c (Workaround)**: "No workaround available" → **True**, but **a is already true**, so **P0** remains.
- **Check d (Deadline)**: "No agreed delivery date" → **False**.
- **Check e (Executive)**: "Sender is Chief Operating Officer" → **True**, but **a is already true**, so **P0** remains.
- **Check f (Urgent Request)**: "Follow usual schedule" → **False**.

## Cautions
- **Condition Order**: Always evaluate a → b → c → d → e → f in sequence. Deadlines (d) and executive status (e) only override if earlier conditions (a, b, c) are false.
- **Urgent Requests (f)**: Explicit requests for immediate action (e.g., "urgent", "immediately") override all conditions except service failure (a).
- **Default P3**: Only apply if all six factors are false. In this case, **a is true**, so P3 is not used.
- **Executive Status (e)**: While true, it does not override service failure (a) or urgent requests (f) in this context.

Current observations and environment feedback always override this skill.