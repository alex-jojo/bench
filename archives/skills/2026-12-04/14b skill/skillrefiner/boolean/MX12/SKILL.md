## Email priority classification

### Task interface

The initial Observation contains the complete email. Each task contains one email.
Submit exactly one of P0, P1, P2, or P3. Submission ends the task.
Each email permits one model output; no exploration or additional tool call is available.

### Public task semantics

The current task concerns one complete email.
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines 6, 24, 47, or 72 hours away all count as present; do not compare the number of hours.

### Classification guidance

**Conditions and priority mapping**:
1. (f) → P0 (Urgent request takes precedence)
2. (a AND b AND c) → P1 (Service failure + business impact + no workaround)
3. (d OR e) → P2 (Deadline or executive sender)
Default: P3 (No conditions met)

**Evaluation order**: Conditions are evaluated sequentially. The first true condition determines the priority. Do not re-evaluate lower conditions after a higher one is satisfied.

**Key rules**:
- Urgent requests (f) override all other factors for P0
- Service failure + business impact + no workaround (a, b, c) map to P1
- Deadlines (d) or executive senders (e) map to P2
- Default to P3 if none apply