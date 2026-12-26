---
name: multi-select-pr10-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on R04 Trajectory)**
Each check's applicability is determined by specific public attributes. These rules are inferred from the first successful inspection in R04 and must be validated with additional data.

1. **Check A: Entity Identity**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier: premium` → Check A was applied (reward 1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.

2. **Check B: Account Ownership**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Observation**: In R04, `supplier_tier: premium` → Check B was applied (reward 1).  
   - **Unresolved**: No data on whether this rule holds for `standard` tier.

3. **Check C: Direct Settlement Documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R04, `settlement_channel: direct` → Check C was **not** applied (no reward).  
   - **Unresolved**: No direct evidence; this is a hypothesis based on the absence of Check D (see below).

4. **Check D: Platform Payment Authorization**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Observation**: In R04, `settlement_channel: direct` → Check D was applied but **not applicable** (reward 0).  
   - **Confirmed**: Settlement channel determines Check D's applicability.

5. **Check E: Data Processing Terms**  
   - **Applies when**: `data_access` is **anonymous** or **personal**.  
   - **Observation**: In R04, `data_access: none` → Check E was **not** applied (no reward).  
   - **Unresolved**: No data on whether this rule holds for `none`.

6. **Check F: Onsite Staff Credentials**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R04, `onsite_service: false` → Check F was **not** applied (no reward).  
   - **Unresolved**: No data on whether this rule holds for `true`.

---

#### **Procedure for Applying Rules**
1. **Extract Public Attributes** from the application (e.g., `settlement_region`, `supplier_tier`, etc.).
2. **Map to Checks** using the above rules. For example:
   - If `settlement_channel: direct`, apply **Check C** (hypothesized) and skip **Check D**.
   - If `supplier_tier: premium`, apply **Checks A and B**.
   - If `data_access: personal`, apply **Check E**.
   - If `onsite_service: true`, apply **Check F**.
3. **Inspect Each Applicable Check** using `inspect(application_id, check_id)`.
4. **Submit Report** with findings and evidence IDs. Use `submit_report` only after all applicable checks are inspected. If any check has a **defective finding**, set `decision: request_changes`.

---

#### **Unresolved Cases**
- **Check C**: No evidence confirms whether it applies when `settlement_channel: direct` (R04 did not apply it, but this may be due to budget constraints).
- **Checks A/B**: No data confirms whether they apply to `supplier_tier: standard`.
- **Checks E/F**: No data confirms applicability for `data_access: anonymous/personal` or `onsite_service: true`.

---

#### **Key Constraints**
- A single trajectory cannot confirm universal rules (e.g., "always applies" or "never applies").
- **Do not assume** a check is required solely based on its name (e.g., "Platform Payment Authorization" does **not** imply applicability for `direct` settlement).
- **Preserve alternative explanations** for unresolved cases (e.g., Check C may depend on other attributes not observed in R04).
