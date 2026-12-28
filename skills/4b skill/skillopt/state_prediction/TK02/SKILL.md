

Each valve can be used exactly once per task. Reusing the same valve in multiple steps is invalid. If a valve is selected, it must be applied exactly once, with no subsequent uses in the sequence.

If valve is V1 and A > B (HIGH), apply delta [-1, 0, -1, 1].
If valve is V1 and A == B (EQUAL), apply delta [1, 0, 0, -1].
If valve is V1 and A < B (LOW), apply delta [0, 1, 1, 0].

If valve is V2 and B > C (HIGH), apply delta [-1, 0, 0, 0].
If valve is V2 and B == C (EQUAL), apply delta [0, 0, 1, -1].
If valve is V2 and B < C (LOW), apply delta [0, 1, 0, 0].

If valve is V3 and C > D (HIGH), apply delta [0, 0, 1, 0].
If valve is V3 and C == D (EQUAL), apply delta [0, 0, 0, 0].
If valve is V3 and C < D (LOW), apply delta [0, 0, 0, 1].
