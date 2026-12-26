---
name: multi-select-pr03-r14
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules
1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R14, `onsite_service: true` triggered inspection of Check F, which was marked *consistent* (reward: 1).  
   - **Unresolved**: No counterexamples yet; need more data to confirm this is a universal rule.

2. **Checks A (Entity Identity) and B (Account Ownership)**  
   - **Observed**: Both were applicable in R14 (reward: 1), but their conditions are **unresolved**.  
   - **Possibility**: May depend on attributes like `supplier_tier` or `data_access`, but no patterns are evident from this single example.  
   - **Untested**: No evidence rules out their dependence on other attributes (e.g., `settlement_region` or `settlement_channel`).

#### Untested Possibilities
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), E (Data Processing Terms)**:  
  - **No inspections** were recorded in R14. Their applicability conditions remain **untested**.  
  - **Hypotheses**:  
    - **C** might depend on `settlement_channel: direct` and `settlement_region`.  
    - **D** could relate to `settlement_channel: platform` and verification records.  
    - **E** might tie to `data_access: personal` and compliance terms.  
  - **Caution**: These are speculative; no evidence yet.

#### Policy Constraints
- Each check depends on **at most two attributes** (e.g., `onsite_service` for F).  
- **No attribute combinations** were confirmed in this example.  
- **Material validity** (e.g., consistent findings) does not override applicability rules.  

#### Submission Procedure
1. **Inspect checks** based on observed attributes:  
   - If `onsite_service: true`, inspect **F**.  
   - For other checks (A, B, C, D, E), **no rules are confirmed**; defer to further data.  
2. **Report**: Include only checks with confirmed applicability (e.g., F in this case) and their findings.  
3. **Decision**: Use `approve` if all applicable checks are *consistent*; otherwise, `request_changes`.  

#### Limitations
- **Single-example bias**: R14 cannot confirm universal rules for A, B, or others.  
- **No evidence** of attribute interactions (e.g., `supplier_tier` and `data_access`).  

**Cite**: Trajectory R14 (steps 1–3).
