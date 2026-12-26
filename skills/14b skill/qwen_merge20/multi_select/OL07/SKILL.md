

# Onboarding Section Selection Skill

**Application Procedure:**
1. **Initialize draft** as an empty array.
2. **Check facts** in the work order: `company_equipment`, `cohort_training`, `cross_city_move`, `support_requested`, `normally_remote`.
3. **Add required sections** in any order, one per turn.
4. **Submit** when the draft contains all required IDs exactly once.

---

## **Conditional Rules**

### ✅ **Required Sections (Based on Facts)**
- **`d` (Equipment handover)**  
  - **Include** if `company_equipment` is **true**.  
  - **Exclude** if `company_equipment` is **false**.  
  - *Conflict note: Some trajectories include `d` when `company_equipment` is false (e.g., R12). This remains **unresolved** and requires further validation.*

- **`e` (Relocation support)**  
  - **Include** if `support_requested` is **true**.  
  - **Exclude** if `support_requested` is **false**.  
  - *Note: `cross_city_move` status does not affect this decision (R03, R15).*

- **`f` (Remote access)**  
  - **Include** if `normally_remote` is **true**.  
  - **Exclude** if `normally_remote` is **false**.  
  - *Conflict note: Some trajectories include `f` when `normally_remote` is false (e.g., R14). This remains **unresolved**.*

- **`a` (Appointment)**  
  - **Always include** (rewarded in all tested cases, R01–R05, R12, R13).  
  - *No dependency on any fact.*

- **`b` (Onboarding contact)**  
  - **Always include** (rewarded in R14, R19).  
  - *No dependency on any fact.*

- **`c` (Training schedule)**  
  - **Include** if `cohort_training` is **true**.  
  - **Exclude** if `cohort_training` is **false**.  
  - *Conflict note: R11 failed due to omission of `c` when `cohort_training` was true. This is a confirmed requirement.*

---

### ❌ **Excluded Sections (Based on Facts)**
- **`x` (Referral award)** and **`y` (Anniversary benefit)**  
  - **Exclude** unless explicitly tied to unobserved facts (e.g., referral history, anniversary date).  
  - *Tested cases (R01, R04, R10) show task failure when included without factual basis.*

- **`c` (Training schedule)**  
  - **Exclude** if `cohort_training` is **false** (R15, R16).

---

## **Unresolved Cases**
- **`d` (Equipment handover)**: Whether required when `company_equipment` is **false** (e.g., R12).  
- **`f` (Remote access)**: Whether required when `normally_remote` is **false** (e.g., R14).  
- **`x` and `y`**: Whether required under unobserved policies (e.g., automatic inclusion for new hires).  
- **`c` (Training schedule)**: Whether required when `cohort_training` is **true** (R11 confirms it is, but R19 excludes it in a case with `cohort_training = true`).  

---

## **Policy Constraints**
- **Exact Match**: The draft must contain **only** the required IDs (no extras, no duplicates).  
- **No Semantic Matching**: Section names (e.g., "relocation support") do not imply dependency on `cross_city_move` or `support_requested` unless explicitly stated in the policy.  
- **Reward Logic**: A reward of 1 confirms inclusion of a required section; 0 indicates an unneeded or invalid section.  

---

**Example Workflow**  
Given:  
- `company_equipment = true`  
- `support_requested = true`  
- `normally_remote = false`  
- `cohort_training = true`  
- `cross_city_move = false`  

**Steps:**  
1. Add `a` (Appointment) → reward=1  
2. Add `b` (Onboarding contact) → reward=1  
3. Add `c` (Training schedule) → reward=1  
4. Add `d` (Equipment handover) → reward=1  
5. Add `e` (Relocation support) → reward=1  
6. Submit → task_success = true  

**Invalid Example:**  
Adding `f` (Remote access) when `normally_remote = false` → reward=0, task failure.  

--- 

**Note:** Always verify against the policy and avoid assuming section requirements based on names. Use only the five defined facts and confirmed rules.