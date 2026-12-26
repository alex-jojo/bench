---
name: multi-select-ol05-r20
description: |
  Provisional Skill: Access Slot Section Inclusion and Field Accuracy
---

### Provisional Skill: Access Slot Section Inclusion and Field Accuracy

**Observations from Trajectory R20:**
- The `access_slot` field in section **f** was incorrectly written as `"2028-07-17 14:00 UTC"` instead of the correct value `"2027-12-13 14:00 UTC"` from the work order's reference. This error caused the task to fail despite other sections being correctly included.
- The `access_slot` field is present in the work order's reference, indicating that **section f** should be included when this data exists.
- The task failed because the final draft included an incorrect field value in section f, which invalidated the entire letter.

**Rule Establishment:**
- **Inclusion Rule:** Section **f** (access slot details) is required **if the `access_slot` field exists in the reference**. The presence of this field in the work order confirms its inclusion.
- **Field Accuracy Rule:** The `access_slot` field **must be copied verbatim** from the reference. Any deviation (e.g., date changes) renders the section invalid, even if other sections are correct.

**Unresolved Alternatives:**
- **Untested Possibility:** Could section f be conditionally included based on other attributes (e.g., `normally_remote` or `cross_city_move`)? The evidence does not clarify this; the inclusion here was solely tied to the `access_slot` field's presence.
- **Evidence-Ruled-Out Possibility:** The inclusion of section f is not contingent on `support_requested` (which is false here). The task failed due to a field error, not exclusion of the section.

**Applicability:**
- Always include section f when the work order contains an `access_slot` value.
- Always copy the `access_slot` field exactly from the reference to avoid invalidating the letter.

**Cited Trajectory:**
- **R20** (task_success: false) demonstrates the criticality of exact field values for section f. The incorrect date in the `access_slot` field caused the failure, even though other sections were correct.
