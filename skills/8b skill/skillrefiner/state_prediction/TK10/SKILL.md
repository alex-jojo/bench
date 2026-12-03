tk10-next-state

## Transition rules

For each valve, compare its connected tanks (left/right) before opening. Apply these specific rules:
- **V1 (A/B):** If A > B (HIGH), increase A by 1; if B > A (LOW), decrease B by 1; if equal, decrease B by 1.
- **V2 (B/C):** If B > C (HIGH), increase B by 1; if C > B (LOW), decrease C by 1; if equal, decrease C by 1.
- **V3 (C/D):** If C > D (HIGH), decrease C by 1; if D > C (LOW), decrease D by 1; if equal, decrease D by 1.

Valve effects only modify levels of tanks it directly connects (V1: A/B, V2: B/C, V3: C/D). Non-connected tanks remain unchanged. All changes happen simultaneously. Clamp levels to ≥0.