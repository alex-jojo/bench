---
name: multi-select-ol01-r19
description: |
  Provisional Skill: Section Inclusion Based on Flags and Uniqueness
---

### Provisional Skill: Section Inclusion Based on Flags and Uniqueness

**Supported Rules:**
1. **Section Uniqueness:** Each section must be written exactly once. Duplicates (e.g., section `a` written twice in trajectory R19) invalidate the task, even if all field values are correct.  
2. **Mandatory Sections:** Sections `a` (position/start date), `b` (contact info), `c` (training details), `d` (handover method/date), and `f` (access slot) are included in the draft for this work order. These may be required by policy regardless of flags, but this cannot be confirmed as a universal rule (e.g., `e` [relocation] or `g` [equipment] were not tested here).  

**Evidence:**  
- Trajectory R19 failed due to a duplicate section `a`, despite all field values being correct. This confirms that **uniqueness is strictly enforced**.  
- The final draft included sections `a`, `b`, `c`, `d`, and `f` with correct field values, but the task still failed. This suggests **missing required sections** (e.g., `e` for relocation or `g` for equipment) may have been omitted, though this is unresolved without further data.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** Sections not listed in the final draft (e.g., `e`, `g`) are not required in this case, but this cannot be generalized (e.g., `e` might be required if `cross_city_move` were true and `support_requested` were true).  
- **Untested:** Whether flags like `company_equipment` (true) or `normally_remote` (true) trigger additional sections (e.g., equipment details or remote work policies).  

**Alternative Explanations:**  
- The failure in R19 could stem from missing required sections (e.g., `e` or `g`) or from the duplicate section `a`. Without comparing to a successful episode, the exact cause remains unresolved.  

**Applicability:**  
This skill applies to tasks where section inclusion depends on both policy and work order flags. Always verify section uniqueness and consider flag dependencies for unresolved cases.
