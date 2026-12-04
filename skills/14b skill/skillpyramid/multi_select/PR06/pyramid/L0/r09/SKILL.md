---
name: multi-select-pr06-r09
description: |
  Provisional Skill for Supplier Review Policy (Instance R09)
---

### Provisional Skill for Supplier Review Policy (Instance R09)

#### **Applicability Rules**
Based on the observed trajectory (R09), the following checks have **established conditions** for applicability:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel` was "direct", and the inspection succeeded (`reward: 1`).  
   - **Evidence**: Trajectory step 1 (inspect C).

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: Here, `data_access` was "personal", and the inspection succeeded (`reward: 1`).  
   - **Evidence**: Trajectory step 3 (inspect E).

---

#### **Unresolved Conditions**
The following checks were **inspected** in this case but their applicability conditions **remain unresolved** due to insufficient evidence or ambiguity:

3. **Check A (Entity identity)**  
   - **Observation**: Applied (`reward: 1`) but no explicit attribute dependency is evident.  
   - **Unresolved**: No direct link to the five public attributes (e.g., `supplier_tier`, `onsite_service`) is confirmed.  
   - **Alternative explanation**: May be always required, but this cannot be concluded from a single example.

4. **Check B (Account ownership)**  
   - **Observation**: Applied (`reward: 1`) but the mismatch finding (`account_owner_mismatch`) does not clarify attribute dependencies.  
   - **Unresolved**: No clear condition on the five attributes (e.g., `supplier_tier`, `settlement_region`) is supported by this data.

5. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this case.  
   - **Unresolved**: No evidence to infer applicability conditions.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this case.  
   - **Unresolved**: No evidence to infer applicability conditions.

---

#### **Policy Constraints**
- **Each check depends on at most two public attributes** (per policy), but this is **not confirmed** for all checks in this case.  
- **No check is universally required** (e.g., "always required" or "never required") based on this single trajectory.  
- **Material defects** (e.g., `account_owner_mismatch`) **do not negate applicability**; they only affect the finding, not the check's requirement.

---

#### **Procedure for Future Applications**
1. **Inspect checks C and E** if `settlement_channel == "direct"` or `data_access == "personal"`, respectively.  
2. **Inspect checks A and B** if additional evidence links them to attributes (e.g., `supplier_tier`, `onsite_service`).  
3. **Skip checks D and F** unless their conditions are resolved via other trajectories.  
4. **Submit a report** with findings for all applicable checks. If any finding is defective (e.g., `account_owner_mismatch`), use `decision: "request_changes"`.

---

#### **Caveats**
- **Unresolved checks** (D, F) and ambiguous conditions (A, B) require further data to confirm.  
- **No assumptions** about "always" or "never" rules are made here.  
- **Evidence IDs** (e.g., `V1`, `V3`) must be preserved in reports but are not part of the policy rules.  

**Trajectory reference**: R09 (steps 1–5).
