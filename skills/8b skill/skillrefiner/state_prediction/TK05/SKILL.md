tk05-next-state

## Transition rules

Valves only modify their directly connected tanks (V1:A/B, V2:B/C, V3:C/D) based on comparison states between those tanks. For each valve:
- **V1 (A-B):** Compare A and B.
  - HIGH (A>B): A-1, B+1
  - EQUAL (A=B): A-1, B+0
  - LOW (A<B): A-1, B+1
- **V2 (B-C):** Compare B and C.
  - HIGH (B>C): B-1, C+1
  - EQUAL (B=C): B-1, C+0
  - LOW (B<C): B-1, C+1
- **V3 (C-D):** Compare C and D.
  - HIGH (C>D): C-1, D+1
  - EQUAL (C=D): C-1, D+0
  - LOW (C<D): C-1, D+1

All changes occur simultaneously. If any level drops below zero, set to zero. No other tanks are modified.