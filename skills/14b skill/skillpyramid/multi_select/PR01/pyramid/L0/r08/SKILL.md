---
name: multi-select-pr01-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Established Applicability Rules (from R08, step 1–4):**
1. **Check C (Direct settlement documents)** applies when **settlement_channel = "direct"**.  
   - *Observation*: Applied in R08 (settlement_channel = "direct") with reward = 1.  
   - *Evidence*: `{"certificate_number":"C1","issuer_verified":true,"valid_on_application_date":true}`.  

2. **Check F (Onsite staff credentials)** applies when **onsite_service = true**.  
   - *Observation*: Applied in R08 (onsite_service = true) with reward = 1.  
   - *Evidence*: `{"applicant_entity_id":"U1","employer_entity_id":"U1","qualification_valid":true}`.  

---

#### **Untested Possibilities (insufficient evidence in R08):**
- **Check A (Entity identity)**: Applied in R08, but no public attributes (e.g., applicant name, credential name) are defined to determine its conditions.  
- **Check B (Account ownership)**: Applied in R08, but no public attributes (e.g., entity IDs) are defined to determine its conditions.  
- **Check D (Platform payment authorization)**: Not applied in R08 (settlement_channel = "direct"). Cannot confirm if it applies when settlement_channel = "platform".  
- **Check E (Data processing terms)**: Not applied in R08 (data_access = "anonymous"). Cannot confirm if it applies when data_access = "personal".  

---

#### **Policy Constraints:**
- Each check depends on **at most two public attributes** (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
- **No assumption** is made about checks not explicitly tied to attributes in this example (e.g., Check A/B).  
- **Uninspected checks** (e.g., Check D/E in R08) are **not ruled out** but remain untested.  

---

#### **Procedure for Future Applications:**
1. **Inspect checks based on public attributes**:  
   - **Check C** if `settlement_channel = "direct"`.  
   - **Check F** if `onsite_service = true`.  
2. **For other checks (A, B, D, E)**:  
   - Perform inspections **only if** additional evidence links them to attributes (e.g., Check D for `settlement_channel = "platform"`, Check E for `data_access = "personal"`).  
3. **Submit report** with findings for all applicable checks (e.g., R08 included A, B, C, F).  
4. **Decision**: Use `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases:**
- **Check A/B**: No public attributes defined to determine their conditions.  
- **Check D/E**: No evidence from this episode to confirm or rule out their applicability.  
- **Supplier_tier**: No checks in R08 depend on this attribute.  

**Cite**: Trajectory R08, steps 1–4.
