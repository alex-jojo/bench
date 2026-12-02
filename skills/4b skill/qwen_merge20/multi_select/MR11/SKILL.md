

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Identify Booking Attributes**: Check the current booking's attributes (`breakout_groups`, `training`, `large_meeting`, `presentation`, `remote_attendees`).
2. **Apply Device Rules**: For each attribute, apply the corresponding device states as per the policy.
3. **Resolve Conflicts**: If two attributes conflict (e.g., `breakout_groups` and `large_meeting`), follow the policy's rule that applies to the most recent or explicitly defined attribute.
4. **Call `ready()`**: Confirm all required devices are on and others are off. If the initial state matches the target, call `ready()` immediately.

## Conditional Rules

### 1. `breakout_groups` is true
- **Devices must be on**: `a`, `b`, `f`, `y`  
- **Devices must be off**: `d`, `x`  
  - **Rationale**: Confirmed by multiple sources (R01, R04, R03, R19). Turning off `d` and `x` leads to task failure when `breakout_groups` is true.

### 2. `training` is true
- **Devices must be on**: `a`, `b`, `c`, `e`  
- **Devices must be off**: `f`, `x`, `y` (if not required by other attributes)  
  - **Rationale**: Supported by R02, R04, R08. `f` is off when `training` is true unless required by another attribute.

### 3. `large_meeting` is true
- **Devices must be on**: `d`, `x`  
- **Devices must be off**: `a`, `b`, `c`, `e` (if not required by other attributes)  
  - **Rationale**: Confirmed by R02, R05, R07. Conflict with `breakout_groups` (if both true) is unresolved.

### 4. `presentation` is true
- **Devices must be on**: `b`, `d`, `f`  
- **Devices must be off**: `a`, `c`, `e`, `x`, `y` (if not required by other attributes)  
  - **Rationale**: Confirmed by R02, R06, R16. Conflict with `breakout_groups` (if both true) is unresolved.

### 5. `remote_attendees` is true
- **Devices must be on**: `y`  
- **Devices must be off**: `a`, `b`, `c`, `d`, `e` (if not required by other attributes)  
  - **Rationale**: Confirmed by R02, R14, R16. Conflict with `breakout_groups` (if both true) is unresolved.

### 6. `presentation` and `remote_attendees` are true
- **Devices must be on**: `a`, `b`, `c`, `d`, `y`  
- **Devices must be off**: `e`, `f`, `x`  
  - **Rationale**: Supported by R16. Conflict with `training` or `large_meeting` is unresolved.

## Unresolved Cases

1. **Conflict between `breakout_groups` and `large_meeting`**:  
   - If both are true, `d` and `x` must be on (from `large_meeting`) but off (from `breakout_groups`). The policy does not resolve this conflict.

2. **Conflict between `presentation` and `breakout_groups`**:  
   - If both are true, `a`, `b`, `f` (from `breakout_groups`) vs. `d`, `f`, `x` (from `presentation`). The policy does not resolve this conflict.

3. **Device `y` in `breakout_groups` and `remote_attendees`**:  
   - `y` must be on for both `breakout_groups` and `remote_attendees`, but the policy does not explicitly confirm this combination.

4. **Device `f` in `training` and `large_meeting`**:  
   - `f` is on for `training` (R04) and `large_meeting` (R05), but the policy does not specify a combined rule.

5. **Device `x` in `large_meeting` and `breakout_groups`**:  
   - `x` is on for `large_meeting` (R02) but off for `breakout_groups` (R01). Conflict unresolved.

## Policy Notes
- Devices can be required by up to two attributes.  
- If two attributes conflict, the policy does not provide a clear resolution, and the task may fail due to untested alternatives.  
- The final `ready()` call must be reserved, and the room is considered ready only when all required devices are on and others are off.

## Example Scenario
**Booking Attributes**: `breakout_groups: true`, `training: true`, `large_meeting: true`  
- **Devices on**: `a`, `b`, `f`, `y` (from `breakout_groups` and `training`)  
- **Devices off**: `d`, `x` (from `breakout_groups`)  
- **Conflict**: `large_meeting` requires `d` and `x` on, but `breakout_groups` requires them off. Task success is uncertain due to unresolved conflict.
```