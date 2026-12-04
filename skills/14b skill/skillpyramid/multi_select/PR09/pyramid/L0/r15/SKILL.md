---
name: multi-select-pr09-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Application Attributes and Check Applicability Rules**  
Based on the observed trajectory **R15**, the following provisional rules are inferred for check applicability. These rules are derived from the first successful inspection of each check and its associated reward. Unresolved conditions and untested checks are noted separately.

---

#### **Established Applicability Rules**
1. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R15, `onsite_service: true` triggered Check F (reward: 1).  
   - **Evidence**: `{"onsite_service": true}` in the application profile.  

2. **Check A (Entity identity)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In trajectory R15, `data_access: "anonymous"` triggered Check A (reward: 1).  
   - **Evidence**: `{"data_access": "anonymous"}` in the application profile.  

3. **Check B (Account ownership)**  
   - **Applies when**: `settlement_channel` is **"direct"**.  
   - **Observation**: In trajectory R15, `settlement_channel: "direct"` triggered Check B (reward: 1).  
   - **Evidence**: `{"settlement_channel": "direct"}` in the application profile.  

---

#### **Untested Checks**  
The following checks were **not inspected** in this trajectory and require further evidence:  
- **Check C (Direct settlement documents)**: No inspection or reward recorded.  
- **Check D (Platform payment authorization)**: No inspection or reward recorded.  
- **Check E (Data processing terms)**: No inspection or reward recorded.  

---

#### **Unresolved Conditions**  
- **Check A**: While `data_access: "anonymous"` triggered Check A, it is unclear if `data_access: "personal"` or `data_access: "none"` would also trigger it.  
- **Check B**: The rule for Check B is inferred from `settlement_channel: "direct"`, but no evidence exists for `settlement_channel: "platform"`.  
- **Check F**: The rule for Check F is inferred from `onsite_service: true`, but no evidence exists for `onsite_service: false`.  

---

#### **Procedure for Applying Rules**  
1. **Inspect checks based on attributes**:  
   - If `onsite_service: true`, inspect Check F.  
   - If `data_access ≠ "none"`, inspect Check A.  
   - If `settlement_channel: "direct"`, inspect Check B.  
2. **Submit report**: Include findings for applicable checks. Use `request_changes` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R15).  

---

#### **Caveats**  
- A single trajectory cannot confirm universal rules. For example, Check A may apply to all `data_access ≠ "none"` cases, but this requires validation across multiple applications.  
- Untested checks (C, D, E) may depend on other attributes (e.g., `settlement_region`, `supplier_tier`) or combinations of attributes.  

**Trajectory Reference**: R15 (steps 1–4).
