

# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Check booking attributes** to determine required device states.
2. **Iterate through conditional rules** in priority order, adjusting devices one at a time.
3. **Verify final state** matches target configuration before calling `ready()`.

## Conditional Rules

### 1. **Training Session (training = true)**
- **Devices 'a', 'b', 'd' must be on** (always required)
- **Devices 'f', 'y' must be off** (always required)
- **Device 'c' is left as-is** (initially on, not confirmed required)
- **If large_meeting = true**:  
  - Add **devices 'e' must be on**  
  - **Device 'x' must be off** (if not already)

### 2. **Breakout Groups (breakout_groups = true)**
- **Device 'a' must be on** (always required)
- **Devices 'd', 'x', 'y' must be off** (always required)
- **Device 'e' must be off** (if large_meeting = false)
- **Device 'b' is always on** (confirmed in multiple cases)

### 3. **Large Meeting (large_meeting = true)**
- **Devices 'a', 'd', 'e' must be on** (always required)
- **Devices 'c', 'x' must be off** (always required)
- **If breakout_groups = true**:  
  - **Device 'f' must be on**  
  - **Device 'y' must be off** (if not already)

### 4. **Remote Attendees (remote_attendees = true)**
- **Device 'd' must be on** (always required)
- **Devices 'x', 'y' must be off** (always required)
- **If training = true**:  
  - **Device 'b' must be on** (confirmed in multiple cases)

### 5. **Presentation (presentation = true)**
- **Device 'a' must be on** (always required)
- **Device 'b' must be on** (always required)
- **Device 'c' must be on** (always required)
- **Device 'd' must be on** (if large_meeting = true or remote_attendees = true)

### 6. **Unconditional Always-On Devices**
- **Devices 'b', 'c' must remain on** in all cases (confirmed in multiple episodes)
- **Device 'a' must be on** when training, large_meeting, or presentation is true

## Unresolved Cases
- **Device 'e'**: May depend on breakout_groups and large_meeting, but no explicit rule confirms this
- **Device 'f'**: Required in some cases (e.g., large_meeting + breakout_groups), but not universally confirmed
- **Device 'x'**: Must be off for remote_attendees and large_meeting, but not confirmed for other scenarios
- **Device 'y'**: Must be off for breakout_groups and training, but not confirmed for other scenarios
- **Device 'c'**: Always on in observed cases, but no explicit rule confirms this

## Exceptions and Precedence
- **Training overrides breakout_groups** for device 'd' (R07 shows 'd' must be off when training is true)
- **Large_meeting takes priority** over breakout_groups for device 'e' (R11 confirms 'e' must be on)
- **Remote_attendees overrides breakout_groups** for device 'd' (R14 shows 'd' must be on)
- **Breakout_groups overrides large_meeting** for device 'x' (R01 shows 'x' must be off)

## Final Check
- **Call ready()** only when:
  - All required devices are on
  - All non-required devices are off
  - No untested devices remain in ambiguous states

## Notes
- **Device 'a'** is always required for training, large_meeting, or presentation
- **Device 'b'** is always on
- **Device 'c'** is always on
- **Device 'd'** is required for large_meeting, remote_attendees, or training
- **Device 'x'** must be off for remote_attendees or large_meeting
- **Device 'y'** must be off for breakout_groups or training

This skill synthesizes 20+ observed patterns while preserving conflicts and unresolved cases. Each rule applies to specific attribute combinations, with precedence given to training, large_meeting, and remote_attendees.