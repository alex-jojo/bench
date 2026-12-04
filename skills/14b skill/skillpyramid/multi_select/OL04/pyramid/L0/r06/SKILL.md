---
name: multi-select-ol04-r06
description: |
  Provisional Skill: Section Inclusion Based on Work Order Flags
---

### Provisional Skill: Section Inclusion Based on Work Order Flags

**Supported Rules:**
1. **Section 'a' (Position & Start Date):** Always required. Observed in all successful episodes (e.g., R06 step 1, reward=1).
2. **Section 'b' (Contact Info):** Always required. Confirmed in R06 step 2 (reward=1).
3. **Section 'f' (Access Slot):** Required when `normally_remote` is true (R06 flag: true). Observed in R06 step 3 (reward=1).
4. **Section 'x' (Referral Code):** **Not required** in this case. Despite being written in R06 (step 4), it earned 0 reward, indicating it was unneeded. The work order lacks a `referral_code` field in its flags, suggesting this section is conditionally required (e.g., only if a referral exists).

**Excluded Possibilities:**
- The draft **must exclude** unneeded sections like 'x' (R06 step 4: reward=0). Including it caused the final draft to fail despite correct fields.

**Unresolved Alternatives:**
- The policy for sections 'd' (relocation) and 'e' (training) is unclear. For example:
  - `cross_city_move` is true (R06 flag), but no relocation section was written. However, `support_requested` is false, which might exclude mandatory relocation details.
  - `cohort_training` is false (R06 flag), so training-related sections (e.g., 'd') might be optional. No evidence confirms this.

**Caveat:** A single episode cannot establish universal rules. For instance, `normally_remote` being true triggered section 'f' here, but other episodes might vary. Always verify against the reference sheet and flags.
