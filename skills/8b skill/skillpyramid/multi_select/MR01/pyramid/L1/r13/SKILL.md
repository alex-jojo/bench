---
name: multi-select-mr01-r13
description: |
  Skill: Device Configuration for Training with Presentation and Breakout Groups (reuses attribute-driven device configuration)
---

### Skill: Device Configuration for Training with Presentation and Breakout Groups  

**Rules Supported:**  
1. **Trigger Condition:**  
   - When `presentation` is true **and** `training` is true, invoke [reuse skill: attribute-driven-device-configuration | when: presentation and training | provides: device states] to handle core device requirements.  
   - When `breakout_groups` is true, invoke [reuse skill: attribute-driven-device-configuration | when: breakout_groups | provides: device states] to deactivate non-essential devices like `d` and `y`.  

**Applicability:**  
- The rules apply when `presentation` and `training` are true, or `breakout_groups` is true.  
- Reuses the canonical attribute-driven configuration skill for device state logic.  

**Unresolved Alternatives:**  
- **Device `d`'s Purpose:** The evidence does not clarify why `d` was initially on but turned off. It could relate to unused audio equipment or a backup monitor, but this remains untested.  
- **Device `y`'s Role:** The trajectory does not confirm if `y` is always off or if its state depends on other attributes (e.g., `remote_attendees`).  

**Evidence Cited:**  
- Trajectory R13: Steps 1–5 show activation of `b`, `c`, `e` and deactivation of `d`, `y` under the given booking attributes.  
- Final `ready()` call succeeded, confirming the target state matched the policy.  

**Limitations:**  
- A single success does not establish universal rules (e.g., `d` might be required in other contexts).  
- The policy’s full logic remains partially inferred.  

**Inputs / Expected Context**  
- Current device states (on-list)  
- Booking attributes: `breakout_groups`, `training`, `presentation`  

**Workflow**  
1. Check if `presentation` and `training` are true. If so, invoke the attribute-driven device configuration skill to activate core devices (`a`, `b`, `c`, `e`).  
2. If `breakout_groups` is true, invoke the same skill to deactivate non-essential devices (`d`, `y`).  
3. Confirm final state matches policy via `ready()`.  

**Verification**  
- Confirm device states match policy rules for active attributes.  
- Ensure no conflicting rules from overlapping attributes.  

**Constraints / Guardrails**  
- Relies on the canonical attribute-driven configuration skill for device state logic.  
- Cannot resolve conflicts between attributes (e.g., `breakout_groups` vs. `training`).  

**Output**  
- Updated device states compliant with booking attributes for training, presentation, and breakout groups.
