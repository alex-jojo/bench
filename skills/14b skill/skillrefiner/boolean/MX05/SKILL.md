## Email priority classification

### Task interface

The initial Observation contains the complete email. Each task contains one email.
Submit exactly one of P0, P1, P2, or P3. Submission ends the task.
Each email permits one model output; no exploration or additional tool call is available.

### Public task semantics

The current task concerns one complete email.
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines 6, 24, 47, or 72 hours away all count as present; do not compare the number of hours.

### Classification guidance

**Conditions and priority mapping:**
1. (a AND b AND c) → P0
2. ((b AND c) OR d) → P1
3. (e AND f) → P1; if f is true and no higher condition matches → P2
Default → P3

**Guardrails:**
- P0 requires all of a (service failure), b (business impact), and c (no workaround). If any is false, skip P0.
- Evaluate conditions strictly in sequence. Once a condition is met, stop evaluating subsequent conditions.
- Explicit urgency (f) alone maps to P2 only if no higher conditions match.