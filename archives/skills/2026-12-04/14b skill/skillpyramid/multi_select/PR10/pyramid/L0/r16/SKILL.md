---
name: multi-select-pr10-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**
Based on the first successful inspection of each check and its process reward, the following rules are **provisionally supported** for the current application attributes (`settlement_region: domestic`, `settlement_channel: platform`, `data_access: anonymous`, `onsite_service: false`, `supplier_tier: standard`):

---

#### **Check A: Entity identity**
- **Applies when**: `data_access ≠ none`  
  - Observed: `data_access: anonymous` → reward **1** (applicable).  
  - **Evidence**: The applicant's name matched the credential (`applicant_name: S1`, `credential_name: S1`).  
- **Untested**: Whether this rule holds for `data_access: personal` or `data_access: none`.

---

#### **Check B: Account ownership**
- **Applies when**: Always required?  
  - Observed: Reward **1** (applicable), but no clear attribute correlation (e.g., `onsite_service: false`, `supplier_tier: standard`).  
  - **Evidence**: Entity IDs matched (`applicant_entity_id: U1`, `account_owner_entity_id: U1`).  
- **Untested**: Whether this rule depends on `supplier_tier` or `onsite_service`.

---

#### **Check C: Direct settlement documents**
- **Does not apply when**: `settlement_channel: platform`  
  - Observed: Reward **0** (inapplicable) despite valid material (`valid_on_application_date: true`).  
  - **Evidence**: Check was skipped for platform-based settlements.  
- **Untested**: Whether this rule applies to `settlement_channel: direct`.

---

#### **Check D: Platform payment authorization**
- **Applies when**: `settlement_channel: platform`  
  - Observed: Reward **1** (applicable).  
  - **Evidence**: Authorization entity and signature verification matched (`authorized_entity_id: U1`, `signature_verified: true`).  
- **Untested**: Whether this rule applies to `settlement_channel: direct`.

---

#### **Check E: Data processing terms**
- **Does not apply when**: `data_access: anonymous`  
  - Observed: Reward **0** (inapplicable) despite valid terms (`terms_present: ["purpose_limitation", "access_control", "deletion"]`).  
  - **Evidence**: Check was skipped for anonymous data access.  
- **Untested**: Whether this rule applies to `data_access: personal`.

---

#### **Check F: Onsite staff credentials**
- **Does not apply when**: `onsite_service: false`  
  - Observed: Reward **0** (inapplicable) despite valid credentials (`employer_entity_id: U1`, `qualification_valid: true`).  
  - **Evidence**: Check was skipped for offsite service.  
- **Untested**: Whether this rule applies to `onsite_service: true`.

---

### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:
   - If `settlement_channel: platform`, inspect **Check D**.
   - If `data_access ≠ none`, inspect **Check A**.
   - If `data_access: personal`, inspect **Check E**.
   - If `onsite_service: true`, inspect **Check F**.
   - If `settlement_channel: direct`, inspect **Check C**.
   - **Check B** is always inspected (no attribute dependency observed).

2. **Submit report**:
   - Include only applicable checks (e.g., in this case: **A, B, D**).
   - Use findings and evidence IDs from successful inspections.
   - If all applicable checks are consistent, decide **approve**; otherwise, **request_changes**.

---

### **Unresolved Cases**
- **Check B**: No attribute dependency confirmed (requires more data).
- **Check C**: Applicability for `settlement_channel: direct` is unknown.
- **Check E**: Applicability for `data_access: personal` is unknown.

**Cite**: Trajectory R16 (steps 1–6).  
**Note**: A single example cannot confirm always/never rules.
