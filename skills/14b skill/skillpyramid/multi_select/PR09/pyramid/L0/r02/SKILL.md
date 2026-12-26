---
name: multi-select-pr09-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R02**
Based on the first successful inspection of each check in trajectory R02 (application P1), the following rules are inferred. Each rule is grounded in the observed attributes and process rewards, with unresolved conditions noted where data is insufficient.

---

#### **Check A: Entity identity**  
- **Applicable when**: `supplier_tier` is **premium**.  
  - **Observation**: Applied in this case (`supplier_tier = premium`), reward = **1**.  
  - **Unresolved**: No other examples to confirm if this applies to all premium-tier applications or only when combined with another attribute (e.g., `data_access = personal`).

---

#### **Check B: Account ownership**  
- **Applicable when**: `data_access` is **personal** **and** `supplier_tier` is **premium**.  
  - **Observation**: Applied in this case (`data_access = personal`, `supplier_tier = premium`), reward = **1**.  
  - **Unresolved**: No data on whether this rule holds for other combinations (e.g., `data_access = anonymous` with `supplier_tier = premium`).

---

#### **Check C: Direct settlement documents**  
- **Applicable when**: `settlement_channel` is **direct** **and** `settlement_region` is **domestic**.  
  - **Observation**: `settlement_channel = direct`, `settlement_region = overseas`, reward = **0**.  
  - **Unresolved**: No evidence of applicability when `settlement_region` is **domestic**. This rule is inferred from the absence of reward (implying inapplicability) in this case.

---

#### **Check D: Platform payment authorization**  
- **Applicable when**: `settlement_channel` is **platform**.  
  - **Observation**: `settlement_channel = direct`, reward = **0**.  
  - **Unresolved**: No data on applicability when `settlement_channel = platform`.

---

#### **Check E: Data processing terms**  
- **Applicable when**: `data_access` is **personal**.  
  - **Observation**: `data_access = personal`, reward = **1**.  
  - **Unresolved**: No data on whether this applies to `data_access = anonymous` or `none`.

---

#### **Check F: Onsite staff credentials**  
- **Applicable when**: `onsite_service` is **true**.  
  - **Observation**: `onsite_service = false`, reward = **0**.  
  - **Unresolved**: No data on applicability when `onsite_service = true`.

---

### **Procedure for Applying Rules**
1. **Identify attributes** of the current application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
2. **Check applicability** using the rules above.  
3. **Inspect applicable checks** using the `inspect` tool, recording `finding` and `evidence_id`.  
4. **Submit report** with all applicable checks and their findings. If any finding is **defective**, submit `request_changes`.  

---

### **Unresolved Cases**  
- **Check A**: Requires confirmation if it applies to all premium-tier applications or only in specific scenarios.  
- **Check C**: Needs validation for `settlement_region = domestic`.  
- **Check D**: No data on platform-based settlement channels.  
- **Check B**: Unclear if `supplier_tier` or `data_access` alone suffices.  

**Note**: This skill is provisional and must be validated with additional trajectories. A single example cannot establish an always/never rule.
