# Email Priority Assessment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assigns priority levels (P0-P3) to emails based on service failure, customer impact, deadlines, executive senders, and urgent requests using the condition-evaluation-priority framework.

## Possible Strategies
1. Check if **a** (service failure) is true → Assign **P0**
2. If **a** is false, check if **(b ∧ c) ∨ d** (customer impact + no workaround or deadline) is true → Assign **P1**
3. If both **a** and **(b ∧ c) ∨ d** are false, check if **e ∨ f** (executive sender or urgent request) is true → Assign **P2**
4. Default to **P3** if none of the above conditions are met

## Retrieved Lessons
- **mx-mx03-h03**: Explicit urgent requests (f) trigger P0, overriding other conditions when a is false
- **mx-mx03-h17**: Deadline (d) and urgent request (f) co-occurrence is handled by organizational policy
- **condition-evaluation-priority**: Ordered condition checking (a → (b ∧ c) ∨ d → e ∨ f) with strict priority mapping

## Execution Checklist
- **Check a**: "internal processing service has failed" → **True**
- **Check b**: "customer has confirmed their work is blocked" → **True**
- **Check c**: "no workaround available" → **True**
- **Check d**: "no delivery date or completion deadline" → **False**
- **Check e**: "sender is executive (COO)" → **True**
- **Check f**: "This is urgent. Please act immediately" → **True**

## Cautions
- Executive sender (e) only triggers P0 if other higher-priority conditions are false
- "Urgent" in body must be explicit; requests to follow usual schedule negate f
- Service failure (a) only triggers P0 if business impact (b) is also present
- Deadline (d) and no workaround (c) are treated as separate factors in condition 2

Current observations and environment feedback always override this skill.