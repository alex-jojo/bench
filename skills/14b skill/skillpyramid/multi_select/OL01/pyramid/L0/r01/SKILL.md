---
name: multi-select-ol01-r01
description: |
  Provisional Skill: Onboarding Letter Section Inclusion
---

### Provisional Skill: Onboarding Letter Section Inclusion

**Supported Rules:**  
- **Section `a` (Position & Start Date):** Always required. Observed in successful steps (R01: step 1, reward=1).  
- **Section `b` (Contact Info):** Always required. Confirmed in R01 (step 2, reward=1).  
- **Section `d` (Handover Details):** Always required. Validated in R01 (step 3, reward=1).  

**Applicability:**  
These sections are included regardless of attributes. The current flags (`company_equipment=true`, `normally_remote=true`) do not override their inclusion.  

**Unresolved Alternatives:**  
- **Sections for equipment or remote setup:** Not tested. The draft omitted sections that might be required if `company_equipment=true` or `normally_remote=true` (e.g., equipment issuance, remote access details). The policy allows sections to depend on up to two attributes, but no evidence confirms their exclusion here.  
- **Relocation sections:** `cross_city_move=false` and `support_requested=false` may rule out relocation-related sections, but this is unconfirmed.  

**Cited Evidence:**  
- R01: Sections `a`, `b`, `d` were rewarded (reward=1), but task_success=false, indicating missing required sections.  
- Flags: `company_equipment=true` and `normally_remote=true` suggest untested dependencies.  

**Note:** A single episode cannot confirm "always" or "never" rules for sections beyond `a`, `b`, and `d`. Future tasks should verify if additional sections are triggered by attributes like `company_equipment` or `normally_remote`.
