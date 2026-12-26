---
name: multi-select-mr09-r16
description: |
  Provisional Skill for Room Setup with Breakout Groups Delegation
---

### Provisional Skill for Room Setup with Breakout Groups Delegation

**Supported Rule:**  
When `presentation` is **true** and `remote_attendees` is **true**, the required devices are **a, b, c, d** (all on) and **f, x** (all off). This is inferred from the successful task in **R16**, where these conditions were met, and the final on-list matched this configuration. If `breakout_groups` is true, the breakout groups configuration is delegated to the [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device adjustments].

**Applicability:**  
This rule applies to scenarios with a presentation and remote attendees. The evidence from **R16** shows that turning on **a, b, c, d** and turning off **f, x** achieved a successful task. Other attributes (e.g., `training`, `large_meeting`, `breakout_groups`) were **false** in this case and did not influence the outcome. If `breakout_groups` is true, the breakout groups configuration is handled by the referenced skill.

**Unresolved Alternatives:**  
- **Untested Possibilities:** It is unclear if other combinations of attributes (e.g., `presentation=true` with `remote_attendees=false`) would require different device states.  
- **Excluded Possibilities:** The evidence rules out the possibility that **f** or **x** should remain on when `presentation` and `remote_attendees` are both true, as their deactivation was necessary for success in **R16**.  

**Caveat:**  
This rule is provisional and based on a single instance. Further testing is needed to confirm if it generalizes to other bookings with the same attribute combination or conflicts with other attributes.

## Workflow
1. Check if `presentation` is true and `remote_attendees` is true.
2. If true, apply the following configuration:
   - Set devices **a, b, c, d** to **on**
   - Set devices **f, x** to **off**
3. Check if `breakout_groups` is true. If true, [reuse skill: breakout-groups-configuration | when: breakout_groups=true | provides: breakout group device adjustments].
4. Verify that all required devices are on and others are off.

## Verification
Confirm that devices **a, b, c, d** are on and **f, x** are off when `presentation` and `remote_attendees` are true. If `breakout_groups` is true, confirm that devices **a, b** are on and **d, x** are off via the delegated skill. Use `ready()` to finalize the configuration once all adjustments are made.

## Constraints / Guardrails
- This skill only applies when `presentation` and `remote_attendees` are explicitly true.
- If `breakout_groups` is true, delegation to `breakout-groups-configuration` is required.
- Does not account for interactions with other attributes like `training`, `large_meeting` (handled by other skills).

## Output
Devices **a, b, c, d** are on, **f, x** are off, and breakout groups configuration is handled via delegation if applicable, with the room marked as ready when all adjustments are complete.
