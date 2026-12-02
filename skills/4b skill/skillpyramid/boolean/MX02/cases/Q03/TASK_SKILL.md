# Email Priority Determination Based on Condition Evaluation Order

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first. The priority is determined by checking conditions in sequence: a (service failure) → (b AND c) (customer affected + no workaround) → d (deadline), e (executive), or f (urgent request) → default (P3).

## Possible Strategies
1. **Check for service failure (a)**: If the email reports a service failure, assign P0.
2. **Check for customer impact and no workaround (b AND c)**: If the customer's business is affected and no workaround is available, assign P1.
3. **Check for deadlines, executive involvement, or urgent requests (d, e, or f)**: If a deadline is stated, the sender is an executive, or there is an explicit urgent request, assign P2.
4. **Default to P3**: If none of the above conditions are true, assign P3.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Ensures conditions are checked in the correct order (a → b AND c → d, e, f → default).
- **MX-mx02-h14**: Delegates to the evaluation sequence for consistent condition checks.
- **MX-mx02-h03**: Uses the sequence to map conditions to priority levels.

## Execution Checklist
- **Check Condition a (Service Failure)**: 
  - Is the email reporting a service failure? 
  - If yes → Assign **P0**.
- **Check Condition b AND c (Customer Affected + No Workaround)**: 
  - Is the customer's business affected? 
  - Is there no workaround available? 
  - If both are true → Assign **P1**.
- **Check Condition d, e, or f (Deadline, Executive, Urgent Request)**: 
  - Is a deadline stated? 
  - Is the sender an executive? 
  - Is there an explicit request for urgent action? 
  - If any are true → Assign **P2**.
- **Default (P3)**: 
  - If none of the above conditions are true → Assign **P3**.

## Cautions
- **Order of Evaluation**: Conditions must be checked in the specified sequence. The first true condition determines the priority.
- **Default Rule**: P3 is only assigned if all conditions (a, b AND c, d, e, f) are false.
- **Executive or Urgent Requests**: Even if the sender is an executive (e) or there is an urgent request (f), these do not override conditions unless explicitly stated in the policy.
- **Workaround Availability**: The presence of a workaround (c is false) does not affect condition a (service failure) or condition b AND c.

Current observations and environment feedback always override this skill.