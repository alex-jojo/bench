---
name: multi-select-mr01-r01
description: |
  Skill: Breakout Groups Configuration using shared device configuration logic
---

### Skill: Breakout Groups Configuration  
**Rule:** When `breakout_groups` is true, invoke the shared device configuration skill to adjust devices **a**, **d**, and **x** according to the attribute-driven policy. Devices not explicitly addressed by this rule (e.g., **b**) retain their initial state unless contradicted by other attributes.  

**Applicability:**  
- **Device a** is required on when `breakout_groups` is true (confirmed by trajectory R01, where turning **a** on contributed to success).  
- **Devices d** and **x** are required off when `breakout_groups` is true (confirmed by trajectory R01, where turning them off resolved discrepancies).  
- **Device b** remains on as it was initially correct and no conflicting attribute applies.  

**Unresolved Alternatives:**  
- Could **device b** be required in all scenarios (e.g., for general room readiness)? The evidence does not rule this out, as it was already on and unchanged.  
- Might other attributes (e.g., `training`, `large_meeting`) indirectly influence device states? The current booking attributes do not activate these, so their impact remains untested.  

**Evidence Cited:**  
- Trajectory R01: Initial state `["b","d","x"]` → final state `["a","b"]` after adjusting **a**, **d**, and **x**. Task success confirms this setup aligns with the policy.  
- No conflicting observations or alternative paths are present in the provided data.  

[reuse skill: attribute-driven-device-configuration | when: breakout_groups is true | provides: attribute-driven device state adjustments]
