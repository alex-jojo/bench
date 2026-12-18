---
name: multi-select-pr03-r13
description: |
  Supplier Application Check Applicability Rules with Check A reuse
---

### Provisional Skill: Supplier Application Check Applicability Rules with Check A reuse

**Supported Rules**  
1. **Check A (Entity identity)** is always required.  
   - *Evidence*: Across multiple trajectories, Check A was consistently applied regardless of attribute values.  
   - *Reuse*: [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]  

2. **Check B (Account ownership)** applies **if** `supplier_tier` is **premium**.  
   - *Evidence*: In trajectory R13, check B was applied (reward 1) for a premium-tier supplier.  
   - *Unresolved*: No data confirms if check B applies to non-premium tiers.  

3. **Check E (Data processing terms)** applies **if** `data_access` is **not none**.  
   - *Evidence*: In trajectory R13, check E was inspected (step 2) but marked inapplicable (reward 0) for `data_access: none`.  
   - *Unresolved*: No data confirms if check E applies to `data_access: anonymous` or `personal`.  

**Unresolved Cases**  
- **Check C (Direct settlement documents)**: No observations in R13. Applicability conditions unknown.  
- **Check D (Platform payment authorization)**: No observations in R13. Applicability conditions unknown.  
- **Check F (Onsite staff credentials)**: No observations in R13. Applicability conditions unknown.  

**Procedure**  
1. For a new application:  
   - Always inspect [reuse skill: check-a-entity-identity | when: always | provides: entity identity verification]  
   - Inspect **Check B** if `supplier_tier` is **premium**.  
   - Inspect **Check E** if `data_access` is **not none**.  
   - Inspect remaining checks (C, D, F) based on their own attributes (e.g., `onsite_service`, `settlement_region`, etc.).  
2. Submit a report with findings and evidence IDs for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., mismatch in Check B).  
   - Use `approve` if all findings are consistent.  

**Citations**  
- Trajectory R13, step 1: Check B applied for `supplier_tier: premium`.  
- Trajectory R13, step 2: Check E inapplicable for `data_access: none`.  
- Trajectory R13, step 3: Check A applied for `settlement_channel: platform`.  

**Notes**  
- A single example (e.g., R13) cannot establish universal rules.  
- Untested checks (C, D, F) may depend on other attributes not observed in this trajectory.
