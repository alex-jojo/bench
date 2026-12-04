## Transition rules

**Valve behavior rules**:
- V1 (A/B): When A > B (HIGH), apply [A:0, B:-1, C:+1, D:+1]. When A < B (LOW), apply [A:0, B:-1, C:0, D:0]. When A = B (EQUAL), apply [A:0, B:-1, C:0, D:0].
- V2 (B/C): When B > C (HIGH), apply [A:0, B:+1, C:-1, D:+1]. When B < C (LOW), apply [A:0, B:0, C:0, D:+1]. When B = C (EQUAL), apply [A:0, B:0, C:0, D:0].
- V3 (C/D): When C > D (HIGH), apply [A:0, B:0, C:+1, D:0]. When C < D (LOW), apply [A:-1, B:0, C:0, D:+1]. When C = D (EQUAL), apply [A:-1, B:-1, C:+1, D:0].

**Constraints**:
- Only tanks explicitly assigned to the valve may be modified (V1:A/B, V2:B/C, V3:C/D). No other tanks may change during the operation.
- For any comparison state (HIGH/EQUAL/LOW) not explicitly defined for a valve, the result is 'UNTESTED' and must not be inferred.