

```markdown
# Skill: Select Required Devices for Booking

## Application Procedure

1. **Enable devices** based on the following rules and the venue's fixed setup policy.
2. **Confirm readiness** by calling `ready()` only after the on-list contains exactly the required devices.
3. **Do not enable unnecessary devices** (e.g., those not tied to attributes or policy).

---

## Conditional Rules

### **Main Lighting (a)**
- **Always required** by the venue's fixed setup policy.
- **Required if**:
  - `training = true` (training session).
  - `large_meeting = true` (large group).
  - `remote_attendees = false` (in-person event).

### **Door Occupancy Sign (b)**
- **Required if**:
  - `remote_attendees = false` (in-person event).
  - `large_meeting = true` (large group).
- **Unresolved**: May be required by fixed policy even if not explicitly tied to attributes.

### **Projector (c)**
- **Required if**:
  - `presentation = true` (presentation planned).
  - `training = true` (training session).
  - `breakout_groups = true` (collaborative work).
- **Excluded if**:
  - `presentation = false` and `training = false`.

### **Video Conferencing Terminal (d)**
- **Required if**:
  - `remote_attendees = true` (remote participants).
  - `breakout_groups = true` (remote attendees split into groups).
- **Excluded if**:
  - `remote_attendees = false`.

### **Shared Whiteboard Link (f)**
- **Required if**:
  - `breakout_groups = true` (collaborative work).
  - `training = true` (training session).
- **Excluded if**:
  - `presentation = false` and `training = false`.

### **Lectern Amplification (e)**
- **Required if**:
  - `presentation = true` (presentation planned).
  - `large_meeting = true` (large group).
- **Unresolved**: May be required by fixed policy even if not explicitly tied to attributes.

### **Background Music (x)**
- **Never required** unless explicitly tied to ambiance or event type (e.g., `presentation = true`).

### **Decorative Lights (y)**
- **Never required** unless explicitly tied to ambiance or event type (e.g., `presentation = true`).

---

## Policy Notes

- **Fixed Setup Policy**: `a` and `b` are always enabled for any event.
- **Conflicts**: 
  - `a` is required by both fixed policy and `large_meeting`.
  - `b` is required by fixed policy and `in-person attendance`.
  - `e` is required by `presentation` and `large_meeting`, but its necessity is untested.

---

## Unresolved Cases

1. **Lectern Amplification (e)**: Required for `presentation` or `large_meeting`, but its inclusion in the on-list may depend on untested fixed policies.
2. **Door Occupancy Sign (b)**: Required for `in-person` events, but its necessity is untested in small meetings.
3. **Shared Whiteboard Link (f)**: Required for `breakout_groups`, but its inclusion may depend on untested fixed policies.

---

## Example

For a **training session with breakout groups, no presentation, and remote attendees**, the required devices are:
- `a` (Main lighting)
- `b` (Door occupancy sign)
- `d` (Video conferencing terminal)
- `f` (Shared whiteboard link)

**Excluded**: `c` (no presentation), `e` (no presentation), `x`, `y`.

---

## Final Check

- **On-list must contain exactly the required devices**.
- **Missing or extra devices** result in failure.
- **Confirm readiness** with `ready()` only after the on-list is correct.
```