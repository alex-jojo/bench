# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Classify email priority (P0-P3) based on service failure, deadlines, executive senders, urgent requests, and business impact according to organizational policy.

## Possible Strategies
1. Check for service failure (a) or deadline (d) first
2. Evaluate business impact (b) or executive sender (e)
3. Assess no workaround (c) or urgent request (f)
4. Default to P3 if none apply

## Retrieved Lessons
- **Executive or Service Failure (P0)**: Prioritize P0 if sender is executive (e) or service failure (a) is reported.
- **Deadline/Workaround Priority**: Assign P1 for deadlines (d) or urgent requests (f) when higher conditions aren't met.
- **Business Impact**: Assign P2 if customer business is affected (b) with no workaround (c).

## Execution Checklist
1. **Check Service Failure or Deadline (a OR d)**:
   - Does the email report a service failure? (a)
   - Is there a stated deadline? (d)
   - ✅ **If either is true**: Assign **P0** (service failure) or **P1** (deadline)
2. **Evaluate Executive Sender or Business Impact (e OR b)**:
   - Is the sender an executive? (e)
   - Is the customer's business affected? (b)
   - ✅ **If either is true**: Assign **P0** (executive) or **P2** (business impact)
3. **Assess No Workaround or Urgent Request (c OR f)**:
   - Is there no workaround available? (c)
   - Is there an explicit urgent request? (f)
   - ✅ **If either is true**: Assign **P1** (urgent request) or **P2** (no workaround)
4. **Default**: If all conditions fail, assign **P3**

## Cautions
- **Order Matters**: Always evaluate conditions in sequence (a/d → e/b → c/f)
- **No Overriding**: Urgent requests (f) do not override service failures (a)
- **Deadline Specificity**: Deadlines (d) only trigger P1 if no higher conditions apply
- **Workaround Dependency**: No workaround (c) only triggers P2 if no higher conditions apply

Current observations and environment feedback always override this skill.