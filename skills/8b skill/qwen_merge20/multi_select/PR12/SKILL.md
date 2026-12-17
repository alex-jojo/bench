

```markdown
# Supplier Application Review Skill

## Application Procedure
1. **Inspect Checks Based on Attributes**:
   - Use the five public attributes (`supplier_tier`, `settlement_channel`, `data_access`, `onsite_service`, `settlement_region`) to determine applicability.
   - Follow the conditional rules below for each check.
2. **Submit Report**:
   - Include **all applicable checks** with their findings and evidence IDs.
   - Use `approve` if all findings are consistent; otherwise, use `request_changes`.
   - Complete all applicable checks even after defects.

---

## Conditional Rules

### **Check A (Entity Identity)**
- **Applicable When**: `applicant_name == credential_name` (material fact).
- **Evidence**: 
  - R01: Applied for `supplier_tier = standard` (reward 1).
  - R02: Applied for `supplier_tier = premium` (reward 1).
  - R05: Applied for `data_access = anonymous` (reward 1).
- **Unresolved**: 
  - May always apply or depend on `data_access` or `settlement_region` (no evidence).

### **Check B (Account Ownership)**
- **Applicable When**: 
  - `supplier_tier == "standard"` (R01, R02).
  - `supplier_tier == "premium"` (R02, R04).
- **Evidence**: 
  - R01: Applied for `supplier_tier = standard` (reward 1).
  - R02: Applied for `supplier_tier = premium` (reward 1).
- **Unresolved**: 
  - Could depend on `settlement_region` or `onsite_service` (no evidence).

### **Check C (Direct Settlement Documents)**
- **Applicable When**: `settlement_channel == "direct"`.
- **Evidence**: 
  - R01: Applied for `settlement_channel = platform` (reward 0) → **inapplicable**.
  - R02: Applied for `settlement_channel = direct` (reward 1).
- **Unresolved**: 
  - Could depend on `settlement_region` (e.g., domestic vs. overseas).

### **Check D (Platform Payment Authorization)**
- **Applicable When**: `settlement_channel == "platform"`.
- **Evidence**: 
  - R01: Applied for `settlement_channel = platform` (reward 1).
  - R02: Not applicable for `settlement_channel = direct` (reward 0).
- **Unresolved**: 
  - Could depend on `settlement_region` (e.g., domestic vs. overseas).

### **Check E (Data Processing Terms)**
- **Applicable When**: 
  - `data_access == "anonymous"` or `data_access == "personal"` (R01, R02).
  - `supplier_tier == "premium"` (R07, R10).
- **Evidence**: 
  - R01: Applied for `data_access = anonymous` (reward 1).
  - R10: Applied for `data_access = personal` (reward 1).
- **Unresolved**: 
  - Could depend on `supplier_tier` (e.g., premium) or `settlement_region`.

### **Check F (Onsite Staff Credentials)**
- **Applicable When**: `onsite_service == true`.
- **Evidence**: 
  - R01: Applied for `onsite_service = false` (reward 0) → **inapplicable**.
  - R02: Applied for `onsite_service = true` (reward 1).
- **Unresolved**: 
  - Could depend on `data_access` or `supplier_tier` (no evidence).

---

## Unresolved Cases

1. **Check A and B**: 
   - Applicability may depend on non-public attributes (e.g., entity IDs) or untested conditions (e.g., `settlement_region`).
2. **Check C and D**: 
   - Rules may interact with `settlement_region` (e.g., domestic vs. overseas), but this is not confirmed.
3. **Check E**: 
   - Could require `supplier_tier == "premium"` in some cases, but this is not universally confirmed.
4. **Check F**: 
   - Applicability may depend on `data_access` or `supplier_tier`, but this is untested.

---

## Notes
- **Material Defects**: A defective finding (e.g., mismatch in Check A) does not invalidate applicability.
- **Tool Call Budget**: Reserve one call for `submit_report`; use remaining calls for inspections.
- **Policy Consistency**: The organization's policy is fixed across applications, but rules for untested checks remain unresolved.

``` 

This skill synthesizes all observed rules, resolves conflicts where possible, and clearly identifies unresolved cases. It provides a structured procedure for inspecting checks based on public attributes while acknowledging limitations in the evidence.