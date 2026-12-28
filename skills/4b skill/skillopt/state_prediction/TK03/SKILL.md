

### Rule: V1 HIGH
If valve V1 is opened and comparison_case is HIGH (A>B), apply delta [1,1,0,0].

### Rule: V2 LOW
If valve V2 is opened and comparison_case is LOW (B<C), apply delta [-1,-1,0,0].

### Rule: V3 LOW
If valve V3 is opened and comparison_case is LOW (C<D), apply delta [-1,1,0,0].

If valve is V2 and comparison_case is EQUAL, then delta = [-1, 0, 0, +1]

If valve is V3 and comparison_case is EQUAL (C and D equal), then delta is [-1, -1, -1, 0]

If valve is V1 and comparison_case is LOW (A < B), then delta is [1, 0, 0, 0]
