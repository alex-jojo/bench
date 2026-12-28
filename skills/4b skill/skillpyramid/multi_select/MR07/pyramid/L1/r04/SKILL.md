---
name: multi-select-mr07-r04
description: |
  **Supported Rules**
---

**Skill Output**  
Based on the trajectory, the following rules and unresolved cases are identified:  

### **Supported Rules**  
1. **Training Sessions Require Projector (c):**  
   - The initial request specifies a **training session** (training = true). The trajectory failed to enable device **c (Projector)**, which is required for training. The final on-list lacked **c**, leading to a failed task. This confirms that **training** directly mandates the projector.  

2. **Remote Attendees Require Video Conferencing Terminal (d):**  
   - The request includes **remote_attendees = true**, and device **d (Video conferencing terminal)** was enabled. This aligns with the policy that remote attendance necessitates video conferencing infrastructure.  

3. **Breakout Groups Require Shared Whiteboard (f):**  
   - The request specifies **breakout_groups = true**, and **f (Shared whiteboard link)** was enabled. This suggests breakout groups may require collaborative tools like a whiteboard.  

### **Excluded Possibilities**  
- **Presentation (a = false):**  
  - The request states **presentation = false**, and no device related to presentations (e.g., projector, screen) was explicitly required. The enabled devices (e.g., **a (Main lighting)**, **d (Video conferencing)**) do not conflict with this.  

- **Large Meeting (large_meeting = false):**  
  - The group is described as small, and no devices specific to large meetings (e.g., multiple projectors, sound systems) were enabled.  

### **Unresolved Alternatives**  
- **Background Music (x):**  
  - Device **x (Background music)** was enabled, but its necessity is not explicitly tied to any attribute (e.g., breakout groups, training). The policy does not mandate it, but its inclusion may be context-dependent (e.g., ambiance for breakout sessions).  

- **Decorative Lights (y):**  
  - Device **y (Decorative lights)** was enabled, but no attribute (e.g., large meeting, presentation) directly links to its requirement. Its inclusion remains unexplained by the evidence.  

### **Key Takeaway**  
The trajectory’s failure stems from omitting **c (Projector)**, which is explicitly required for **training**. Other devices (e.g., **d**, **f**) align with their attributes, but **x** and **y** lack clear policy justification. Future tasks should prioritize enabling **c** for training sessions and verify that other devices are tied to explicit attributes.

--- SKILL 2 ---
name: enable-devices-based-on-attributes
description: Enables devices according to the specified attributes and fixed setup policy.

# Enable Devices Based on Attributes

## Purpose
This skill enables room devices based on the booking attributes and venue policy, ensuring only required devices are active.

## When to Use
- When attributes (presentation, training, remote_attendees, breakout_groups, large_meeting) are defined
- When a fixed setup policy applies for always-required devices

## Inputs / Expected Context
- Attributes: presentation (boolean), training (boolean), remote_attendees (boolean), breakout_groups (boolean), large_meeting (boolean)
- Device catalog: a (main lighting), b (door occupancy sign), c (projector), d (video conferencing terminal), e (lectern amplification), f (shared whiteboard link), x (background music), y (decorative lights)

## Workflow
1. [reuse skill: enable-devices-based-on-attributes | when: attributes defined | provides: device enabling]  
2. Apply fixed setup policy for untested devices (e.g., b)

## Verification
- Confirm on-list contains exactly the required devices
- Ensure no unnecessary devices are enabled

## Constraints / Guardrails
- Only enable devices explicitly tied to attributes
- Do not enable devices without clear policy justification
- Fixed setup devices (e.g., b) are enabled by default if untested

## Output
Enabled device IDs matching the booking's attributes and venue policy
