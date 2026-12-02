---
name: multi-select-mr05-r16
description: |
  Skill: Device Configuration for Presentations with Remote Attendees (with breakout group reuse)
---

### Skill: Device Configuration for Presentations with Remote Attendees (with breakout group reuse)  
**Rules:**  
- **Required devices:** `a`, `b`, `c`, `d` are **on** when `presentation` is true **and** `remote_attendees` is true.  
- **Disabled devices:** `f`, `x` are **off** in this scenario (no training, small meeting, no breakout groups).  
- **Policy applicability:** Devices are governed by at most two attributes. For example, `a`/`b` (presentation/display), `c`/`d` (audio), and `f`/`x` (training/large meeting).  

**Workflow**  
1. [reuse skill: device-configuration-breakout-groups | when: breakout_groups = true | provides: a/b on, d/x off]  
2. If `presentation` is true and `remote_attendees` is true:  
   - Turn on `c` (if off).  
3. If `training` is false and `large_meeting` is false:  
   - Turn off `f` and `x` (if on).  
4. Confirm final states match the target configuration before calling `ready()`.  

**Verification**  
- Final `on` list must include **a**, **b**, and **c** (if applicable), and exclude **d**, **f**, and **x** (if applicable).  
- Reward points are earned for toggling **a** (on), **b** (on), **c** (on), **d** (off), **f** (off), and **x** (off).  

**Constraints / Guardrails**  
- **No dependency** on `breakout_groups` unless explicitly true.  
- **No override** for device states already correct in the initial setup.  
- Must be used in conjunction with higher-level skills that handle attribute-specific rules (e.g., `training` or `large_meeting`).  

**Output**  
- Target device states: **a** and **b** are **on**, **d**, **f**, and **x** are **off** (unless overridden by other attributes).  
- Ready to proceed with additional configuration for other attributes.
