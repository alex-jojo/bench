name: tk11-next-state
description: Predict the complete state after one action.

## Transition rules
Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Effects
V1 (A/B): Compare A-B. HIGH (A>B) → A-1, B+1; LOW (A<B) → A+1, B-1; EQUAL → D+1.
V2 (B/C): Compare B-C. HIGH (B>C) → B-1, C-1; LOW (B<C) → B-1; EQUAL → no change.
V3 (C/D): Compare C-D. HIGH (C>D) → C+2; LOW (C<D) → C+1, D-1; EQUAL → C+1, D-1.

### Guardrails
Only the two tanks explicitly assigned to a valve (V1: A/B, V2: B/C, V3: C/D) may be modified during activation. All other tanks remain unchanged. Clamp negative levels to zero.