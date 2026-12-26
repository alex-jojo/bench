# Email Priority Evaluation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically evaluate email priority based on a predefined order of conditions, ensuring the highest urgency is addressed first.

## Possible Strategies
Evaluate conditions in order: a (service failure) → (b AND c) (customer affected + no workaround) → d (deadline) → e (executive) or f (urgent request) → default (P3). Assign priority based on the first true condition.

## Retrieved Lessons
- **Email Priority Evaluation Sequence**: Strictly follow condition order (a → b AND c → d → e/f → default).
- **MX-mx02-h08**: Ensure conditions are checked in exact order; avoid misinterpreting facts like deadlines or executive status unless all higher-priority conditions are false.
- **MX-mx02-h14**: Delegates to the evaluation sequence for consistent results.

## Execution Checklist
1. **Check Condition a (Service Failure)**:  
   - The email states the service is running normally → **a is false**.

2. **Check Condition b AND c (Customer Affected + No Workaround)**:  
   - Customer's work is blocked (b is true), but a workaround is available (c is false) → **b AND c is false**.

3. **Check Condition d (Deadline Stated)**:  
   - Deadline of 09:00 on November 10 is explicitly mentioned → **d is true**. Assign **P2**.

4. **Check Condition e (Executive Involvement)**:  
   - Sender is an executive (e is true), but **d is already true**, so this step is skipped.

5. **Default (P3)**:  
   - Only if all conditions are false, but **d is true**, so this step is not triggered.

## Cautions
- Conditions must be evaluated in the specified order (a → b AND c → d → e/f → default).  
- Executive involvement (e) or urgent requests (f) do not override conditions unless explicitly stated in the policy.  
- Current observations and environment feedback always override this skill.