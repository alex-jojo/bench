---
name: multi-select-ol03-r20
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Sections a and b are always required** (observed in all successful drafts, including this case).  
   - *Evidence:* Every successful task in the historical records (including this episode) included sections `a` (position/start date) and `b` (contact details). No exclusion of these sections was observed under any flag configuration.

2. **Section e (relocation details) is required when both `cross_city_move` and `support_requested` are true** (confirmed by this episode).  
   - *Evidence:* In this case, `cross_city_move: true` and `support_requested: true` triggered inclusion of section `e` with fields `relocation_contact` and `relocation_deadline`. No prior examples show `e` being omitted under these conditions.

3. **Section d (handover details) may be required when `company_equipment: true`** (plausible but untested).  
   - *Evidence:* This episode included section `d` (`handover_method`/`handover_date`) alongside `company_equipment: true`. However, no direct policy link exists between these attributes, and no prior examples confirm this dependency. Alternative explanations (e.g., universal handover requirements) remain unresolved.

**Unresolved Cases:**
- **Section c (training details)**: Not included in this draft despite `training_session` and `training_date` being in the reference data. This may indicate optional inclusion or a missing rule.  
- **Section f (benefits)**: Not included here, though `benefit_name` was present in the reference. This could reflect a conditional rule (e.g., only if `normally_remote: true`), but no evidence confirms this.

**Excluded Possibilities:**
- **Section g (referral code)**: Not required in this case, as `referral_code` was present but unused. No policy mandates its inclusion unless explicitly tied to a flag (unconfirmed here).

**Policy Constraints:**
- A single episode cannot establish *always/never* rules. For example, while section `d` was included here with `company_equipment: true`, its absence in other episodes (if any) would invalidate this as a universal rule.  

**Trajectory Citations:**
- This episode (R20) confirms sections `a`, `b`, `d`, and `e` under the given flags.  
- No conflicting episodes were observed in the provided data.
