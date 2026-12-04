## Email priority classification

### Task interface

The initial Observation contains the complete email. Each task contains one email.
Submit exactly one of P0, P1, P2, or P3. Submission ends the task.
Each email permits one model output; no exploration or additional tool call is available.

### Public task semantics

The current task concerns one complete email.
If using the deadline feature d, it means only whether an explicit deadline exists: d=1 when present and d=0 when absent. Deadlines 6, 24, 47, or 72 hours away all count as present; do not compare the number of hours.

### Classification guidance

Conditions are evaluated in strict order: (a AND b AND c) → P0, (e OR f) → P1, d → P2, default P3. Once a condition is matched, evaluation stops. This ensures service failures with business impact override urgency requests and deadlines, aligning with failure modes where lower-priority conditions were incorrectly applied when higher ones were already met.