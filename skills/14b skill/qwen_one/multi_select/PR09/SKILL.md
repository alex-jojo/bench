

### Reusable Skill for Supplier Application Review

#### **Check Applicability Rules**
Each check is evaluated based on the supplier's profile attributes. The rules are derived from historical inspection outcomes and their correlation with attributes:

---

#### **Check A: Entity Identity**
- **Applicable always**  
  Always required, regardless of attributes.  
  ✅ *Evidence*: All inspections in all trajectories returned reward 1 (applies) for Check A, even when findings were defective (e.g., R04, R19).

---

#### **Check B: Account Ownership**
- **Applicable always**  
  Always required, regardless of attributes.  
  ✅ *Evidence*: All inspections in all trajectories returned reward 1 (applies) for Check B, even when findings indicated mismatches (e.g., R15, R20).

---

#### **Check C: Direct Settlement Documents**
- **Applicable if `settlement_channel == "direct"`**  
  Required when the supplier uses direct payment.  
  ⚠️ *Unresolved*: Conflicting evidence (e.g., R02: `settlement_channel == "direct"` but reward 0; R16: `settlement_channel == "direct"` and reward 1).  
  ✅ *Partial support*: Most cases where `settlement_channel == "direct"` had reward 1 (e.g., R16, R20).

---

#### **Check D: Platform Payment Authorization**
- **Applicable if `settlement_channel == "platform"`**  
  Required when the supplier uses platform-based payments.  
  ✅ *Evidence*: Rewards were 1 in most cases where `settlement_channel == "platform"` (e.g., R03, R06), though some exceptions exist (e.g., R07, R11).

---

#### **Check E: Data Processing Terms**
- **Applicable if `data_access != "none"`**  
  Required when the supplier has access to anonymous or personal data.  
  ⚠️ *Unresolved*: Conflicting evidence (e.g., R03: `data_access == "none"` but reward 1; R07: `data_access == "none"` and reward 0).  
  ✅ *Partial support*: Most cases with `data_access == "personal"` or `"anonymous"` returned reward 1 (e.g., R01, R05).

---

#### **Check F: Onsite Staff Credentials**
- **Applicable if `onsite_service == true`**  
  Required when the supplier provides onsite services.  
  ✅ *Evidence*: Rewards were 1 in all cases where `onsite_service == true` (e.g., R03, R04), and 0 when `onsite_service == false` (e.g., R06, R13).

---

### **Procedure for Submitting the Report**
1. **Inspect all checks** based on the rules above.
2. **Include only applicable checks** in the report.
3. **Decision logic**:
   - If any applicable check has a defective finding (e.g., `subject_identity_mismatch`, `direct_settlement_material_invalid`), submit `request_changes`.
   - If all applicable checks are consistent, submit `approve`.

### **Example Submission**
For an application with:
- `settlement_channel == "direct"`
- `data_access == "personal"`
- `onsite_service == true`

**Applicable checks**:
- A (always)
- B (always)
- C (settlement_channel is direct)
- F (onsite_service is true)

**Report**:
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V4"}
  ],
  "decision": "approve"
}
```

### **Notes**
- **Unresolved cases**: Check C and Check E require further validation due to conflicting evidence.
- **Counterexamples**: Always validate with the latest tool responses, as historical patterns may not align with new data.