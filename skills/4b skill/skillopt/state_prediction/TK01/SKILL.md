

## Valve Delta Rules

### V1
- **EQUAL** (A=B): [0, +1, 0, 0]
- **HIGH** (A>B): [0, 0, 0, 0]
- **LOW** (A<B): [0, -1, 0, 0]

### V2
- **LOW** (B<C): [0, -1, +1, 0]
- **HIGH** (B>C): [0, 0, 0, 0]

### V3
- **EQUAL** (C=D): [0, 0, 0, 0]
- **HIGH** (C>D): [0, 0, +1, 0]
- **LOW** (C<D): [-1, 0, -1, +1]

If valve is V1 and comparison is EQUAL (A=B), then delta = [0, 0, 0, 0]

If valve is V2 and comparison is HIGH (B > C), then delta = [0, 0, 0, 0]

If valve is V3 and comparison is EQUAL (C=D), then delta = [0, 0, 0, 0]
