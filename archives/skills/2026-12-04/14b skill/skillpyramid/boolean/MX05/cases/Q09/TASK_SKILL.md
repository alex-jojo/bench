# Email Priority Evaluation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) by sequentially evaluating conditions: service failure + business impact + workaround exists → P0; no workaround or deadline → P1; executive sender or urgent request → P2; else P3.

## Possible Strategies
1. Check if service failure (a), business impact (b), and workaround exists (¬c) are all true → assign P0.
2. If not, check if no workaround (c) or deadline (d) is true → assign P1.
3. If not, check if sender is executive (e) or urgent request (f) is true → assign P2.
4. Default to P3 if none apply.

## Retrieved Lessons
- **priority-evaluation-ordered-conditions**: Conditions must be evaluated in strict order (P0 → P1 → P2 → P3). A service failure with business impact and available workaround triggers P0.
- **Service-Failure-Business-Impact-No-Workaround-P0**: If no workaround exists (c is true), this overrides other conditions. But in this case, c is false (workaround exists).
- **MX-mx05-h15**: Confirms that when a is false, other conditions are evaluated. Here, a is true, so P0 applies.

## Execution Checklist
1. **Identify service failure (a)**: Check if the email reports a service failure.  
   - In this case: "internal processing service has failed" → **a = true**.
2. **Check business impact (b)**: Confirm the customer's work is blocked.  
   - "customer has confirmed that their work is blocked" → **b = true**.
3. **Verify workaround availability (¬c)**: Determine if a workaround exists.  
   - "workaround is available" → **c = false**, so **¬c = true**.
4. **Apply P0 condition**: If a, b, and ¬c are all true → assign **P0**.  
   - All three are true → **P0** is assigned.
5. **Ignore lower conditions**: Since P0 is triggered, no further checks for P1/P2/P3 are needed.

## Cautions
- **Strict Evaluation Order**: Always check P0 conditions first. Lower conditions (P1/P2) are irrelevant if P0 applies.
- **Workaround Availability**: The presence of a workaround (¬c) negates P0 conditions unless a and b are also true.
- **Sender Role (e)**: Executive sender (e = true) only affects priority if no higher conditions (P0) are met.

Current observations and environment feedback always override this skill.