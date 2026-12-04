---
name: multi-select-mr07-r07
description: |
  Provisional Skill
---

### Provisional Skill

**Rule:** When `presentation`, `remote_attendees`, and `training` are all true, devices **a**, **b**, and **c** must be on. Device **f** must be off. Device **y** should not be on.

**Evidence for Inclusion:**
- Turning on **a**, **b**, and **c** earned rewards (1 point each), indicating they are required under these conditions (Trajectory R07, steps 1–3).
- Turning off **f** (initially on) earned a reward (step 4), suggesting it is not required when `remote_attendees` is true.
- Turning on **y** earned no reward (step 5), implying it is unrelated to the current booking attributes.

**Evidence for Exclusion:**
- Device **y** is not part of the target setup, as its activation did not contribute to success (step 5, reward 0).
- The final call to `ready` failed (task_success: false), likely due to **y** being on or other unaddressed devices (e.g., **d**, **e**).

**Unresolved Alternatives:**
- The status of **d** and **e** (initially on, not modified) is unclear. They may be required for other attributes (e.g., `large_meeting` is false, but their role is unspecified).
- The policy allows devices to depend on **at most two** attributes. It is unresolved whether **a**, **b**, or **c** depend on combinations like `presentation + training` or `remote_attendees + training`.

**Applicability:**  
This rule applies to bookings with `presentation`, `remote_attendees`, and `training` all true. It does not address `large_meeting` or `breakout_groups` in this case.
