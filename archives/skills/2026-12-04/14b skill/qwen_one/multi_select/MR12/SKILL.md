

### Reusable Skill for Room Setup

**Supported Rules:**
- **Always turn on devices `a` and `b`** regardless of booking attributes.
- **Turn on device `c`** if `training` is true.
- **Turn on device `d`** if `remote_attendees` is true.
- **Turn on device `e`** if `large_meeting` is true.
- **Turn on device `f`** if `breakout_groups` is true.
- **All other devices (e.g., `x`, `y`, `d`/`e` when not required by attributes)** should be turned off.

**Applicability:**
- These rules are derived from successful episodes where `a` and `b` were consistently on, and other devices were activated based on specific attributes. For example:
  - `c` was on in all successful cases where `training` was true (e.g., **R12, R13, R20**).
  - `d` was on when `remote_attendees` was true (e.g., **R05, R08, R17**).
  - `e` was on when `large_meeting` was true (e.g., **R08, R09, R17**).
  - `f` was on when `breakout_groups` was true (e.g., **R01, R04, R05, R13, R20**).

**Unresolved Cases:**
- **Conflict in attribute dependencies**: Some episodes (e.g., **R04**) had `large_meeting` true but `e` was off, contradicting the rule that `e` should be on for `large_meeting`. This may indicate exceptions when other attributes (e.g., `breakout_groups`) override specific rules.
- **Ambiguity in device roles**: Devices like `x` and `y` were consistently turned off in successful cases, but their exact exclusion criteria remain unclear.

**Citations:**
- `a` and `b` always on: **R01, R04, R05, R08, R09, R12, R13, R16, R17, R20**.
- `c` for `training`: **R12, R13, R16, R17, R20**.
- `d` for `remote_attendees`: **R05, R08, R17**.
- `e` for `large_meeting`: **R08, R09, R17**.
- `f` for `breakout_groups`: **R01, R04, R05, R13, R20**.

**Final Note:**
This skill prioritizes consistent patterns but acknowledges unresolved conflicts (e.g., `e` in **R04**) and potential attribute overrides. Further analysis of failed episodes (e.g., **R02, R06, R11**) may refine these rules.