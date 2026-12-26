---
name: multi-select-ol02-r05
description: |
  Provisional Skill: Onboarding Section Inclusion Rules
---

### Provisional Skill: Onboarding Section Inclusion Rules

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required. Observed in all successful steps (R05: step 1, reward=1).
2. **Section 'b' (Contact Info):** Always required. Observed in all successful steps (R05: step 2, reward=1).
3. **Section 'd' (Handover Method/Date):** Required when `company_equipment` is true (R05: `company_equipment`=true, step 3, reward=1).
4. **Section 'y' (Benefit Name):** **Excluded** when `support_requested` is true. In R05, `support_requested`=true, but section 'y' was included with a valid field value (`benefit_name="book voucher"`), yet reward=0. This suggests 'y' is not required under this condition.

**Unresolved Alternatives:**
- **Section for Relocation Support:** `support_requested`=true (R05) likely requires a different section (not 'y') related to relocation details (e.g., `relocation_contact`, `relocation_deadline`). These fields exist in the reference but were untested in this episode.
- **Section 'y' Applicability:** The evidence rules out 'y' when `support_requested`=true, but its inclusion in other scenarios (e.g., `normally_remote`=true) remains untested.

**Citations:**
- R05: `company_equipment`=true → section 'd' included (reward=1).
- R05: `support_requested`=true → section 'y' included (reward=0), indicating exclusion.
