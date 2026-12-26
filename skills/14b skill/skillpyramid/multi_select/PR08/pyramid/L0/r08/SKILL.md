---
name: multi-select-pr08-r08
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### Applicability Rules for Checks
Each check is evaluated based on the application's attributes. Observations from trajectory **R08** establish the following conditions:

---

**A. Entity identity**  
- **Applicable:** Always required (reward = 1 in this case).  
- **Observation:** The applicant's name matched the credential (`supplier_name == credential_name`).  
- **Unresolved:** No attributes explicitly trigger this check, but it was rewarded as applicable. May be a fixed requirement.

---

**B. Account ownership**  
- **Applicable:** Always required (reward = 1 in this case).  
- **Observation:** Applicant and account owner entity IDs matched (`applicant_entity_id == account_owner_entity_id`).  
- **Unresolved:** No attributes explicitly trigger this check. May be a fixed requirement, but further data is needed to confirm.

---

**C. Direct settlement documents**  
- **Applicable:** When `settlement_channel == "direct"`.  
- **Observation:** Reward = 1 for this application (`settlement_channel: "direct"`).  
- **Confirmed:** Documents were valid (certificate number, issuer verification, and date validity).

---

**D. Platform payment authorization**  
- **Applicable:** When `settlement_channel == "platform"`.  
- **Observation:** Reward = 0 for this application (`settlement_channel: "direct"`).  
- **Confirmed:** Not required for direct settlements.

---

**E. Data processing terms**  
- **Applicable:** When `data_access == "personal"`.  
- **Observation:** Reward = 1 for this application (`data_access: "personal"`).  
- **Confirmed:** Terms for purpose limitation, access control, and deletion were present.

---

**F. Onsite staff credentials**  
- **Applicable:** When `onsite_service == true AND supplier_tier == "premium"`.  
- **Observation:** Reward = 0 for this application (`onsite_service: true`, `supplier_tier: "standard"`).  
- **Unresolved:** No other examples provided to confirm this rule. May require further validation.

---

### Procedure for Applying Rules
1. **Check A & B:** Include always, regardless of attributes.  
2. **Check C:** Include if `settlement_channel == "direct"`.  
3. **Check D:** Include if `settlement_channel == "platform"`.  
4. **Check E:** Include if `data_access == "personal"`.  
5. **Check F:** Include only if `onsite_service == true` **and** `supplier_tier == "premium"`.  

### Report Submission
- Include **only** checks with confirmed applicability (A, B, C, E in this case).  
- Use findings and evidence IDs from successful inspections.  
- Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

### Unresolved Cases
- **A & B:** No attributes explicitly trigger these checks. Further data is needed to confirm if they are always required.  
- **F:** Rule inferred from one example. Additional applications with `supplier_tier == "premium"` are needed to confirm.  

**Trajectory Reference:**  
- **R08** (Steps 1–6): Observations for checks A–F.  
- **R08** (Step 7): Report submission with checks A, C, E (omitted B, D, F).  

--- 

This skill is provisional and must be refined with additional data.
