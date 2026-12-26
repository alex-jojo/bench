---
name: multi-select-pr04-r14
description: |
  Provisional Skill for Supplier Review Policy with Reused Applicability Logic
---

### Provisional Skill for Supplier Review Policy

#### Applicability Rules Derived from Trajectory R14

**Check D (Platform payment authorization)**  
- **Applies when**: `settlement_channel == "platform"`  
- **Observation**: In this case, `settlement_channel` is "platform", and the check was applied (reward=1). The evidence shows a valid authorization match.  
- **Unresolved**: No other examples to confirm if this rule holds universally.  

**Check F (Onsite staff credentials)**  
- **Applies when**: `onsite_service == true`  
- **Observation**: `onsite_service` is true here, and the check was applied (reward=1). The evidence confirms valid credentials.  
- **Unresolved**: No counterexamples to confirm this rule.  

**Check E (Data processing terms)**  
- **Applies when**: `data_access == "personal"`  
- **Observation**: `data_access` is "personal", and the check was applied (reward=1). The evidence shows all required terms are present.  
- **Unresolved**: No data to confirm if this rule applies to "anonymous" or "none" access.  

**Check B (Account ownership)**  
- **Applies when**: Always required?  
- **Observation**: Applied (reward=1), but the finding was "account_owner_mismatch". No attributes directly link to this check.  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_tier` or `settlement_region`.  

**Check A (Entity identity)**  
- **Applies when**: Always required?  
- **Observation**: Applied (reward=1), with a "consistent" finding. No attributes directly link to this check.  
- **Unresolved**: Cannot confirm if this check is always required or depends on attributes like `supplier_name` or `data_access`.  

**Check C (Direct settlement documents)**  
- **Unresolved**: Not inspected in this trajectory. No evidence to determine applicability.  

---

#### Procedure for Applying Rules  
1. **Determine applicable checks** using [reuse skill: determine-check-applicability-based-on-attributes | when: before inspection | provides: list of checks to inspect].  
2. **Inspect checks** based on the determined list.  
3. **Submit report** with findings for all applicable checks.  
   - If any finding is defective (e.g., B's "account_owner_mismatch"), submit `request_changes`.  
   - Use evidence IDs from inspections (e.g., `V1` for D, `V5` for B).  

#### Unresolved Cases  
- **Check C**: No evidence to determine conditions for applicability.  
- **Checks A and B**: No attribute-based rules confirmed; may be always required or depend on unobserved conditions.  

---  
**Cited Trajectory**: R14 (steps 1–6).  
**Unresolved**: Rules for A, B, and C require further data.
