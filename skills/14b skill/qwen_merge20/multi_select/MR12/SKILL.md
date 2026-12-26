

```markdown
# Device Configuration Skill for Room Setup

## Application Procedure

1. **Assess Attributes**: Determine the values of the following attributes from the request:
   - `training` (true for training sessions)
   - `remote_attendees` (true if remote participation is needed)
   - `presentation` (true if a presentation is planned)
   - `large_meeting` (true for large groups)
   - `breakout_groups` (true if attendees split into groups)

2. **Enable Required Devices**: Based on the attributes, enable the following devices one at a time:
   - **Always Required**:  
     - `a` (Main lighting)  
   - **Conditional Requirements**:  
     - `d` (Video conferencing terminal) **if** `remote_attendees = true`  
     - `c` (Projector) **if** `presentation = true`  
     - `b` (Door occupancy sign) **if** `large_meeting = true`  
     - `f` (Shared whiteboard link) **if** `breakout_groups = true`  
     - `e` (Lectern amplification) **if** `presentation = true` **or** `training = true`  

3. **Confirm Completion**: Call `ready()` **only once** after enabling all required devices. Ensure the on-list matches the required set exactly (no extra devices).

---

## Conditional Rules

### Required Devices by Attribute

| Attribute               | Required Device(s)                                                                 |
|------------------------|------------------------------------------------------------------------------------|
| `remote_attendees = true` | `d` (Video conferencing terminal)                                                 |
| `presentation = true`     | `c` (Projector), `e` (Lectern amplification)                                      |
| `large_meeting = true`    | `b` (Door occupancy sign)                                                         |
| `breakout_groups = true`  | `f` (Shared whiteboard link)                                                      |
| `training = true`         | `a` (Main lighting), `b` (Door occupancy sign), `e` (Lectern amplification)      |

### Always Required
- `a` (Main lighting) is **always required** regardless of other attributes.

### Exclusions
- **Never required**:  
  - `x` (Background music)  
  - `y` (Decorative lights)  
- **Not required unless explicitly triggered**:  
  - `c` (Projector) and `e` (Lectern amplification) are only required for `presentation = true` or `training = true`.  
  - `b` (Door occupancy sign) is only required for `large_meeting = true`.  

---

## Unresolved Cases

- **Ambiguity in `a` (Main lighting)**: Some sources suggest it is always required, while others link it to `training` or `breakout_groups`. No definitive rule excludes it from non-training scenarios.
- **Unclear dependency for `b` (Door occupancy sign)**: May be required for `large_meeting = true` alone, but not tested for small groups.
- **Role of `e` (Lectern amplification)**: Required for `presentation = true` or `training = true`, but not confirmed in all contexts (e.g., no evidence for `training = true` and `presentation = false`).
- **`f` (Shared whiteboard link) for `breakout_groups = true`**: Confirmed in some cases but not universally tested (e.g., may not be required if `presentation = true`).

---

## Policy Notes

- **No device is required unless explicitly tied to an attribute**. Device names do not imply requirements (e.g., `f` is not named "training" but is required for `breakout_groups = true`).
- **Failed submissions indicate missing or extra devices**, but they do not confirm device requirements for untested cases.
- **Each device must be evaluated independently** based on the given attributes. Overlapping conditions (e.g., `training = true` and `presentation = true`) may require multiple devices but must not include unneeded ones.
- **Device `a` (Main lighting) is always required**, even if other attributes are false.

---

## Example Workflow

For a request with:  
- `training = true`  
- `remote_attendees = false`  
- `presentation = true`  
- `large_meeting = false`  
- `breakout_groups = false`  

**Required Devices**:  
- `a` (Main lighting)  
- `c` (Projector)  
- `e` (Lectern amplification)  

**Steps**:  
1. Enable `a` → reward +1  
2. Enable `c` → reward +1  
3. Enable `e` → reward +1  
4. Call `ready()` → task success if no extra devices are enabled.
```