tk09-next-state

## Transition rules

Infer how the requested action changes the pre-action state. Compare the recorded before and after states within each applicable case. Cite supporting observations and identify unresolved effects. A failed attempt can contain valid transitions.

### Valve Effects
For any valve, when opened, its effect is determined by comparing its two connected tanks. The right tank's level changes as follows:
- HIGH (left > right): right tank decreases by 1
- EQUAL: right tank increases by 1
- LOW (left < right): right tank increases by 1

### Guardrails
1. Valves only modify levels of their directly connected tanks (V1:A/B, V2:B/C, V3:C/D). No cross-connection effects allowed.
2. Only apply valve effects for tested comparison cases; untested cases should not be assumed.
3. All changes from that opening happen together. If a resulting level is below zero, set it to zero.