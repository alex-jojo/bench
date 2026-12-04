---
name: multi-select-ol04-r05
description: |
  Provisional Skill for Onboarding Letter Section Inclusion
---

### Provisional Skill for Onboarding Letter Section Inclusion

**Established Rules from Observations (Trajectory R05):**
- **Sections `a` and `b` are always required** (position/start date, contact info) regardless of flags.  
- **Section `d` (handover method/date) is included when `company_equipment` is true** (observed here: `company_equipment: true`).  
- **Section `e` (relocation contact/deadline) is included when `support_requested` is true** (observed here: `support_requested: true`).  
- **Section `f` (access slot) is included when `normally_remote` is true** (observed here: `normally_remote: true`).  

**Unresolved Alternatives and Untested Possibilities:**
- **Other combinations of flags** (e.g., `cross_city_move: true` or `cohort_training: true`) may trigger additional sections not seen here.  
- **Section `f` (access slot)** could depend on other factors (e.g., `cross_city_move` or `training_session`), but no evidence rules this out.  
- **Sections not used here** (e.g., `c`, `g`, etc.) may be conditionally required under different flag configurations.  

**Key Constraints:**
- A single example cannot confirm "always" or "never" rules. For instance, `section f` might be required in non-remote cases under untested conditions.  
- The policy allows sections to depend on **at most two attributes**, but this case only tests single-attribute dependencies.  

**Evidence Summary:**  
- **Included:** `a`, `b`, `d`, `e`, `f` based on `company_equipment`, `support_requested`, and `normally_remote` flags.  
- **Excluded:** No evidence of exclusion for other sections in this case.  
- **Untested:** Multi-attribute dependencies, other flag combinations, and unused sections.
