

### Skill: Toggle the Inspection Pair Track

**Rule**: Pressing a button toggles the presence of the track corresponding to its inspection pair (K1: AB, K2: CD, K3: BE). If the track exists, it is removed; if absent, it is added. Other tracks remain unchanged.

**Applicability**:
- **K3 (BE)**: Consistently toggles BE across all trajectories. For example:
  - H01: BE is removed after K3.
  - H05: BE is added after K3 when absent.
  - H08: BE is removed then added again.
- **K1 (AB)**: Mostly toggles AB when present or absent, though some trajectories (e.g., H02, H08) show CD added instead. This may indicate edge cases or additional rules not captured here.
- **K2 (CD)**: Inconsistent behavior, but some trajectories (e.g., H02, H05) align with toggling CD.

**Unresolved Cases**:
- **K1 and K2**: Some steps show unrelated track changes (e.g., H02: K1 adds CD, H01: K2 removes AC). These may involve secondary effects or exceptions not fully explained by the current rule.

**Examples**:
- **H02**: K3 removes BE (present) → correct. K1 adds AB (absent) but CD is added instead (inconsistent).
- **H07**: K3 removes BE (present) → correct. K2 removes AC (connected to C) → possibly a secondary effect.
- **H16**: K1 adds AB (absent) → correct. K2 adds BC (absent) → inconsistent with CD toggle.

**Conclusion**: The primary skill is toggling the inspection pair track. Discrepancies in K1/K2 may require further data or context.