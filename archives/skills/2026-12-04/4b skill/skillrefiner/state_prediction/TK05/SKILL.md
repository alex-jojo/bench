## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Effects
V1: When A > B (HIGH), apply -1 to A and +1 to B; when A < B (LOW), apply -1 to A and 0 to B; when equal, apply 0 to both.
V2: When B > C (HIGH), apply 0 to B and +1 to C; when B < C (LOW), apply 0 to B and +1 to C; when equal, apply 0 to both.
V3: When C < D (LOW), apply +1 to C and 0 to D; when C > D (HIGH), apply 0 to C and -1 to D; when equal, apply 0 to C and +1 to D.

### Enforcement Rules
- Only modify tanks explicitly assigned to the valve (V1: A/B, V2: B/C, V3: C/D)
- Changes must be -1/0/+1 across all tanks
- Valve behavior is fixed per comparison state (HIGH/EQUAL/LOW); no variable behavior allowed for same-valve operations under same conditions