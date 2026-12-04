---
name: multi-select-pr06-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
1. **Check C (Direct settlement documents)** applies **if** `settlement_channel` is **direct**.  
   - *Evidence*: In trajectory R18, `settlement_channel: direct` triggered a successful inspection (reward=1) with valid document verification.  
   - *Untested possibility*: Whether `settlement_region` (e.g., overseas) or `supplier_tier` (e.g., premium) affects this check.  

2. **Check D (Platform payment authorization)** does **not** apply **if** `settlement_channel` is **direct**.  
   - *Evidence*: In trajectory R18, `settlement_channel: direct` resulted in reward=0 for Check D, indicating inapplicability.  
   - *Untested possibility*: Whether this check applies when `settlement_channel: platform` (not observed here).  

#### **Unresolved Conditions**
- **Checks A, B, E, F**: No evidence from this trajectory defines their applicability rules.  
  - *Example*: Check A (Entity identity) was applicable in R18 regardless of attributes, but this may not generalize.  
  - *Note*: A single example cannot establish "always required" or "never required" rules.  

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel: direct`, inspect **Check C**.  
   - If `settlement_channel: platform`, inspect **Check D**.  
   - For other checks (A, B, E, F), no attribute-based rules are confirmed; inspect if required by policy or additional data.  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; use `request_changes` if any defective findings are observed.  

#### **Caveats**
- **No attribute overlap**: Rules for Checks C and D depend only on `settlement_channel`.  
- **Unconfirmed checks**: A, B, E, F require further data to define their conditions.  
- **Budget constraints**: Prioritize inspections to avoid exhausting the 12-call limit.  

#### **Trajectory Reference**
- **R18**: Confirmed Check C applicability for `settlement_channel: direct` and Check D inapplicability for the same condition.  

---  
*This skill is provisional and must be validated with additional trajectories.*
