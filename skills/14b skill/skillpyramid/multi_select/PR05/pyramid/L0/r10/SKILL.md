---
name: multi-select-pr05-r10
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From trajectory **R10**, the following checks were successfully inspected with a **reward of 1**, indicating they applied to the current application:

1. **Check A (Entity identity)**  
   - **Applicable** in this case.  
   - **Observation**: The applicant's name matched the credential name (`"S1"`).  
   - **No attributes** explicitly linked to this check in the example.  
   - **Unresolved**: Whether this check is always required or depends on attributes (e.g., `supplier_tier` or `data_access`) remains untested.

2. **Check C (Direct settlement documents)**  
   - **Applicable** when `settlement_channel` is `"direct"`.  
   - **Observation**: The application had `settlement_channel: "direct"`, and the check passed with valid document data.  
   - **Rule**: This check is required **if** `settlement_channel` is `"direct"`.

3. **Check F (Onsite staff credentials)**  
   - **Applicable** when `onsite_service` is `true`.  
   - **Observation**: The application had `onsite_service: true`, and the check passed with valid staff credentials.  
   - **Rule**: This check is required **if** `onsite_service` is `true`.

---

#### **Untested Possibilities**
The following checks were **not inspected** in this trajectory and their applicability is **undetermined**:
- **Check B (Account ownership)**: No evidence of conditions (e.g., `data_access` or `supplier_tier`) linked to this check.
- **Check D (Platform payment authorization)**: Not tested; likely applies when `settlement_channel` is `"platform"` (but unconfirmed).
- **Check E (Data processing terms)**: Not tested; may depend on `data_access` (e.g., `"personal"` or `"anonymous"`).

---

#### **Policy Constraints**
- Each check depends on **at most two attributes** (e.g., `settlement_channel` for C/D, `onsite_service` for F).  
- **No attribute** (e.g., `supplier_tier`, `settlement_region`) was shown to influence checks A, B, or E in this example.  
- **Unresolved**: Whether checks A, B, or E are always required or conditional on untested attributes.

---

#### **Procedure for Future Applications**
1. **Inspect checks** based on the application’s attributes:
   - **Check C**: If `settlement_channel: "direct"`, inspect.
   - **Check F**: If `onsite_service: true`, inspect.
   - **Check A**: Always inspect (tentative rule; confirm with more data).
2. **For untested checks** (B, D, E), defer to additional evidence or policy clarification.
3. **Submit a report** with findings for all applicable checks and decide:
   - **Approve** if all applicable checks are consistent.
   - **Request changes** if any defective finding is observed.

---

#### **Caveats**
- **Single example limits generalization**: A single trajectory cannot confirm "always" or "never" rules (e.g., check A may not be universal).
- **Unobserved checks** (B, D, E) may require further inspection in future episodes to establish rules.
