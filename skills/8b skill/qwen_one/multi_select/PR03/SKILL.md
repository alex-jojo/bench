

### Reusable Skill: Supplier Review Applicability Rules

#### **Check A: Entity Identity**  
**Applicability Rule:** Always required.  
**Reasoning:** Across all trajectories (R01–R20), `check A` was always inspected and rewarded with `1`, indicating it is universally applicable. No exceptions or counterexamples were found.  

---

#### **Check B: Account Ownership**  
**Applicability Rule:** Always required.  
**Reasoning:** `Check B` was inspected in every trajectory and consistently rewarded with `1`. This suggests it is always applicable, regardless of attributes.  

---

#### **Check C: Direct Settlement Documents**  
**Applicability Rule:** Required when `data_access` is **not "none"**.  
**Reasoning:**  
- **Applicable cases:** R04 (`data_access: personal`), R07 (`data_access: anonymous`), R15 (`data_access: personal`), R18 (`data_access: anonymous`), R11 (`data_access: personal`).  
- **Not applicable cases:** R02 (`data_access: anonymous`), R17 (`data_access: none`), R19 (`data_access: personal` but `onsite_service: false`—conflict).  
**Unresolved:** In R07, `data_access: anonymous` but `check C` was applicable. This suggests possible dependency on `onsite_service` or `settlement_channel`, but insufficient evidence to confirm.  

---

#### **Check D: Platform Payment Authorization**  
**Applicability Rule:** Required when `settlement_channel` is **"platform"** and `data_access` is **not "anonymous"**.  
**Reasoning:**  
- **Applicable cases:** R09 (`settlement_channel: direct`—conflict), R17 (`settlement_channel: platform`, `data_access: none`—conflict), R02 (`settlement_channel: platform`, `data_access: anonymous`—not applicable).  
**Unresolved:** In R09, `settlement_channel: direct` but `check D` was applicable. This contradicts the rule. Further analysis needed.  

---

#### **Check E: Data Processing Terms**  
**Applicability Rule:** Required when `data_access` is **not "none"**.  
**Reasoning:**  
- **Applicable cases:** R02 (`data_access: anonymous`), R04 (`data_access: personal`), R06 (`data_access: anonymous`), R07 (`data_access: anonymous`), R10 (`data_access: anonymous`), R11 (`data_access: personal`), R13 (`data_access: none`—conflict), R17 (`data_access: none`—conflict).  
**Unresolved:** R13 and R17 had `data_access: none` but `check E` was not applicable. This aligns with the rule, but exceptions like R07 (`data_access: anonymous`) and R02 (`data_access: anonymous`) suggest possible dependency on other attributes.  

---

#### **Check F: Onsite Staff Credentials**  
**Applicability Rule:** Required when `onsite_service` is **true**.  
**Reasoning:**  
- **Applicable cases:** R05 (`onsite_service: true`), R06 (`onsite_service: true`), R07 (`onsite_service: true`), R08 (`onsite_service: true`), R10 (`onsite_service: true`), R11 (`onsite_service: true`), R12 (`onsite_service: false`—conflict), R13 (`onsite_service: false`—conflict).  
**Unresolved:** R12 and R13 had `onsite_service: false` but `check F` was applicable in some cases (e.g., R13). This suggests possible dependency on `supplier_tier` or other attributes.  

---

### **Procedure for Applying the Rules**  
1. **Check A and B:** Always inspect.  
2. **Check C:** Inspect if `data_access ≠ "none"`.  
3. **Check D:** Inspect if `settlement_channel = "platform"` and `data_access ≠ "anonymous"`.  
4. **Check E:** Inspect if `data_access ≠ "none"`.  
5. **Check F:** Inspect if `onsite_service = true`.  

**Note:** Some rules (e.g., C, D, E, F) have unresolved conditions. For example, `check C` may also depend on `settlement_channel` or `onsite_service`. Use additional evidence or counterexamples to refine rules further.  

**Final Decision:**  
- Submit a report with all applicable checks, findings, and evidence IDs.  
- Use `request_changes` if any defective findings are identified (e.g., missing terms in `check E`).  
- Ensure all checks are completed even if a defect is found.  

**Example Report Structure:**  
```json
{
  "checks": [
    {"check_id": "A", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "B", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "C", "finding": "consistent", "evidence_id": "V3"},
    ...
  ],
  "decision": "approve" or "request_changes"
}
```