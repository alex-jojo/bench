

```markdown
# Room Setup Skill for Booking Attributes

## Application Procedure
1. **Identify Booking Attributes**: Check the current booking's attributes: `training`, `breakout_groups`, `large_meeting`, `remote_attendees`, `presentation`.
2. **Apply Rules**: For each attribute, determine the required devices to turn on or off based on the following rules.
3. **Resolve Conflicts**: If two rules conflict, check if they apply under different conditions. If unresolved, note the ambiguity.
4. **Finalize State**: Call `ready()` only when all required devices are on and all others are off. Ensure no device is left in an incorrect state.

---

## Conditional Rules

### 1. **Training (true)**
- **Devices on**: `a`, `b`, `c`, `e`  
  - These are required for training sessions, as confirmed in multiple instances (R01, R05, R12, R15, R20).

### 2. **Breakout Groups (true)**
- **Devices on**: `b`, `d`, `f`  
  - Required for group collaboration, as per R01, R03, R05, R13, R17, R20.  
- **Devices off**: `x`, `y`  
  - These are not required when `breakout_groups` is true, as per R01, R03, R05, R13, R17, R20.  
  - **Conflict**: R01 and R03 both say `a`, `b`, `f` are on, while R05 and R13 say `d`, `e`, `f` are on. This conflict remains unresolved.

### 3. **Large Meeting (true)**
- **Devices on**: `e`, `f`  
  - Required for large-scale setups, as in R02, R05, R15, R20.  
- **Devices off**: `x`, `y`  
  - These are not required when `large_meeting` is true, as per R05, R15, R20.

### 4. **Remote Attendees (true)**
- **Devices on**: `y`  
  - Required for remote access, as in R07, R11, R14, R19.  
- **Devices off**: `x`  
  - Not required when `remote_attendees` is true, as per R11, R14, R19.

### 5. **Presentation (true)**
- **Devices on**: `d`  
  - Required for presentations, as in R07, R17, R20.  
- **Devices off**: `x`, `y`  
  - Not required when `presentation` is true, as per R07, R17, R20.

---

## Unresolved Cases

1. **Device `f`**:  
   - Conflicting rules: R01 and R03 say `f` is on when `breakout_groups` is true, while R05 and R13 say `f` is on when `large_meeting` is true. No clear resolution exists for when both `breakout_groups` and `large_meeting` are true.

2. **Device `y`**:  
   - Conflicting rules: R14 and R19 say `y` is on for `breakout_groups`, while R11 and R19 say `y` is on for `remote_attendees`. No clear resolution exists for when both attributes are true.

3. **Device `x`**:  
   - Conflicting rules: R01 and R03 say `x` is off when `breakout_groups` is true, while R15 and R19 say `x` is off when `large_meeting` is false. No clear resolution exists for when both attributes are false.

4. **Device `d`**:  
   - Conflicting rules: R07 and R17 say `d` is on for `presentation`, while R05 and R13 say `d` is on for `breakout_groups`. No clear resolution exists for when both attributes are true.

5. **Device `c`**:  
   - Conflicting rules: R05 and R12 say `c` is on for `training`, while R07 and R15 say `c` is on for `presentation`. No clear resolution exists for when both attributes are true.

---

## Notes
- **Policy Constraint**: Devices are required by at most two attributes. If a device is required by more than two, the policy may not fully apply.
- **Task Success**: A failed submission indicates the final state did not match the target for the observed case. This is not a general rule but specific to the episode.
- **Initial State**: The room starts in the state shown in the booking observation. Adjustments are made step-by-step to reach the target state.
```