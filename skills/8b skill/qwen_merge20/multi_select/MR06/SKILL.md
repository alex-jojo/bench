

```markdown
# Room Setup Skill for MR06

## Application Procedure
1. **Check booking attributes**: Determine the values of `presentation`, `remote_attendees`, `training`, `large_meeting`, and `breakout_groups`.
2. **Initialize device states**: Start with the current observation's on-list.
3. **Apply conditional rules** in priority order (see below), setting switches one at a time and verifying the updated on-list after each change.
4. **Call `ready()`** when all required devices are on and others are off. If the starting state already matches the target, call `ready()` immediately.

## Conditional Rules

### 1. **Breakout Groups (breakout_groups = true)**
- **Required on**: `a`, `b`, `f`  
- **Required off**: `d`, `x`, `y`  
- **Exception**: If `large_meeting = true`, also ensure `e` is on (R04, R14).  

### 2. **Large Meeting (large_meeting = true)**
- **Required on**: `e`, `f`  
- **Required off**: `d`, `x`, `y`  
- **Exception**: If `breakout_groups = true`, also ensure `a`, `b` are on (R04, R14).  

### 3. **Training (training = true)**
- **Required on**: `a`, `b`  
- **Required off**: `e` (if `large_meeting = false`)  
- **Exception**: If `breakout_groups = true`, also ensure `e` is on (R13, R14).  

### 4. **Remote Attendees (remote_attendees = true)**
- **Required on**: `b`, `x`  
- **Required off**: `y`  
- **Exception**: If `large_meeting = true`, `x` may stay on (R06, R10).  

### 5. **Presentation (presentation = true)**
- **Required on**: `a`  
- **Exception**: If `training = true`, `a` may also be required (R12, R17).  

### 6. **Default Off (if no attribute applies)**
- **Required off**: `c`, `d`, `e`, `x`, `y` (unless explicitly required by an attribute).  

## Unresolved Cases
- **Conflict between `large_meeting` and `breakout_groups`**:  
  - If both are true, `e` and `f` are on (large_meeting), and `a`, `b`, `f` are on (breakout_groups).  
  - **Uncertainty**: Whether `d` should be on/off depends on other attributes (R02, R11).  

- **Device `c`**:  
  - Required on by `training` (R03, R13) but off in some cases (R02, R05).  
  - **Uncertainty**: Whether `c` is tied to `training` or `breakout_groups`.  

- **Device `d`**:  
  - Required on when `breakout_groups = false` (R03) but off when `breakout_groups = true` (R01).  
  - **Uncertainty**: No rule explicitly governs `d` in all scenarios.  

- **Device `y`**:  
  - Required off when `remote_attendees = true` (R10, R16) but on in some cases (R05, R11).  
  - **Uncertainty**: Whether `y` is tied to `breakout_groups` or `training`.  

- **Device `x`**:  
  - Required on when `large_meeting = true` (R04, R10) but off in others (R02, R06).  
  - **Uncertainty**: Whether `x` is tied to `remote_attendees` or `large_meeting`.  

## Notes
- **Priority Order**: Apply rules in the order listed above to resolve conflicts (e.g., `breakout_groups` overrides `large_meeting` for `d`/`x`).  
- **Final Check**: If the starting state matches the target (e.g., all required devices are on), call `ready()` without changes.  
- **Failed Submissions**: Treat as evidence against the observed case only (e.g., R02’s task failure does not invalidate prior rules).  

```