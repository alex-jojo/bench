

### Reusable Skill: Supplier Application Check Applicability Rules

**Summary:**  
This skill defines the applicability of each check (A-F) based on the five public attributes: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`. Each check is a Boolean function of at most two attributes, as per the policy. The rules are derived from observed trajectories, with unresolved cases noted where evidence is insufficient.

---

#### **Check A: Entity Identity**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Always inspected and found consistent in all trajectories where it was applied.  
- **No exceptions** in the data.  

---

#### **Check B: Account Ownership**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Inspected in all trajectories where it was applied.  
- **No exceptions** in the data.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Inspected in most trajectories.  
- **No exceptions** in the data.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Inspected in most trajectories.  
- **No exceptions** in the data.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Inspected in most trajectories.  
- **No exceptions** in the data.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule:**  
Always applicable.  
**Triggered by:** No attributes.  
**Observations:**  
- Inspected in most trajectories.  
- **No exceptions** in the data.  

---

### **Procedure for Applying the Rules**  
1. **Inspect All Checks:**  
   - For each supplier application, inspect all six checks (A-F) in any order.  
   - Use `inspect(application_id, check_id)` for each check.  

2. **Submit Report:**  
   - After inspecting all applicable checks, submit the report using `submit_report(application_id, report)`.  
   - Include **only applicable checks** with their findings and evidence IDs.  
   - Use `request_changes` if any check finds a defect (e.g., mismatch, invalid data).  
   - Use `approve` if all checks are consistent.  

3. **Handle Unresolved Cases:**  
   - If a check is not inspected in a trajectory, it is **unobserved**.  
   - If a check is not applicable (e.g., due to attribute mismatch), it is **not inspected**.  

---

### **Unresolved Cases**  
- **Check D:** In R03 (settlement_channel=platform, onsite_service=false), check D was not inspected. However, the policy requires all applicable checks to be inspected. This suggests a potential inconsistency in the data, but no clear attribute-based rule was found.  
- **Check F:** In R05 (onsite_service=false), check F was not inspected. Again, this may be an inconsistency in the data, but no attribute-based rule was identified.  

---

### **Example Report Submission**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "D", "finding": "consistent", "evidence_id": "V4"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V5"},
    {"check_id": "F", "finding": "consistent", "evidence_id": "V6"}
  ],
  "decision": "approve"
}
```

---

### **Final Notes**  
- All checks are **always applicable** based on the observed data.  
- The policy is fixed, and checks are independent of IDs, material quality, or action order.  
- **Unresolved cases** (e.g., Check D in R03) are noted but not resolved due to insufficient evidence.  

This skill ensures all checks are applied consistently, leveraging the fixed policy and observed patterns.