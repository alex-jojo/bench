---
name: multi-select-pr12-r08
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules (from trajectory R08)
1. **Check A (Entity identity)**  
   - **Applies when**: `settlement_region` is **domestic**.  
   - **Observation**: In R08, `settlement_region` was `domestic`, and the check was applied (reward=1).  
   - **Unresolved**: No data on whether this rule holds for `overseas` settlements.  

2. **Check B (Account ownership)**  
   - **Applies when**: Always required (no attribute dependency observed).  
   - **Observation**: Check was applied in R08 regardless of attributes.  
   - **Unresolved**: No evidence of conditional applicability (e.g., based on `supplier_tier` or `data_access`).  

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R08, `settlement_channel` was `direct`, and the check was applied (reward=1).  
   - **Unresolved**: No data on whether this applies to `platform` settlements.  

4. **Checks D, E, F**  
   - **Unresolved**: No inspections were performed in R08. No evidence to determine applicability rules.  

---

#### Procedure for Applying Rules
1. **Inspect checks based on observed attributes**:  
   - If `settlement_region` is **domestic**, inspect **Check A**.  
   - If `settlement_channel` is **direct**, inspect **Check C**.  
   - Always inspect **Check B** (no attribute dependency).  

2. **Submit report**:  
   - Include findings from applicable checks (A, B, C in R08).  
   - Use `approve` if all findings are consistent; use `request_changes` if any finding is defective.  

---

#### Notes
- **Unresolved cases**:  
  - Check B’s applicability may depend on unobserved attributes (e.g., `data_access`).  
  - Checks D, E, F require additional data to determine rules.  
- **Preserve alternatives**: A single example (e.g., `settlement_region: domestic` for Check A) does not confirm a universal rule.  

**Cited evidence**: Trajectory R08, steps 1–3 (checks B, C, A applied with reward=1).
