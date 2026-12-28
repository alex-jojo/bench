

Ordered decisions: [valve] must be unique across all steps. If a valve is opened in prior steps, it is excluded from subsequent choices. Default: each step must select a valve not used in previous steps.

If valve is V2 and comparison is HIGH (B > C), apply delta [0, 1, -1, 0]

If valve is V2 and comparison is EQUAL (B = C), apply delta [-1, 0, 1, 0]

If valve is V3 and comparison is LOW (C < D), apply delta [-1, 0, 0, 1]
