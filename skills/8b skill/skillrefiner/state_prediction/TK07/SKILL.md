## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Effects
- **V1 (A-B):** 
  - HIGH (A>B): B-1
  - EQUAL (A=B): A-1, B+1
  - LOW (A<B): A+1
- **V2 (B-C):** 
  - HIGH (B>C): C-1
  - EQUAL (B=C): B-1, C+1
  - LOW (B<C): B+1, C-1
- **V3 (C-D):** 
  - HIGH (C>D): D-1
  - EQUAL (C=D): C-1, D+1
  - LOW (C<D): C+1, D-1

### Guardrails
- Valves only modify directly assigned tanks (V1:A/B, V2:B/C, V3:C/D). No cross-connection effects allowed.
- All changes apply simultaneously; negative values clamp to 0.