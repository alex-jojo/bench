

# Device Requirements for Meeting Setup

## Application Procedure
1. Evaluate the request attributes: `large_meeting`, `remote_attendees`, `training`, `presentation`, `breakout_groups`.
2. Enable devices sequentially based on the conditional rules below.
3. Confirm readiness with `ready()` only when the on-list matches the required devices exactly.
4. Use the catalog IDs: `a` (Main lighting), `b` (Door occupancy sign), `c` (Projector), `d` (Video conferencing terminal), `e` (Lectern amplification), `f` (Shared whiteboard link).

## Conditional Rules
- **Always Required**:
  - `a` (Main lighting): Required for all meetings (confirmed in R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
  - `b` (Door occupancy sign): Required for large meetings (`large_meeting = true`) and training sessions (`training = true`) (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

- **Conditional on Attributes**:
  - `d` (Video conferencing terminal): Required if `remote_attendees = true` (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
  - `c` (Projector): Required if `presentation = true` (R03, R04, R05, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
  - `e` (Lectern amplification): Required if `training = true` (R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
  - `f` (Shared whiteboard link): Required if `breakout_groups = true` (R04, R06, R13, R14, R15, R16, R17, R18, R19, R20).

- **Excluded Devices**:
  - `x` (Background music) and `y` (Decorative lights): Not required under any observed conditions (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

## Unresolved Cases
- **Door occupancy sign (b)**: While required for large meetings and training sessions, its necessity for small meetings or non-training sessions remains unclear (R02, R04, R12, R18).
- **Video conferencing terminal (d)**: Enabled in non-remote scenarios (e.g., R19) but not explicitly tied to breakout groups (R13, R16).
- **Shared whiteboard link (f)**: Required for breakout groups (R14, R15), but its necessity in non-breakout scenarios is untested (R01, R02, R03).
- **Lectern amplification (e)**: Required for training sessions (R18), but its necessity for presentations without training is unresolved (R11, R12).

## Precedence and Exceptions
- **Training sessions**: Always require `e` (Lectern amplification) and `b` (Door occupancy sign) regardless of other attributes (R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
- **Large meetings**: Require `a` (Main lighting) and `b` (Door occupancy sign) regardless of other attributes (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).
- **Remote attendees**: Always require `d` (Video conferencing terminal) regardless of meeting size (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).

## Final Notes
- **Never enable unnecessary devices**: Enabling `c` (Projector) or `e` (Lectern amplification) without `presentation = true` or `training = true` results in failure (R02, R03, R11).
- **Exact device list**: The final on-list must match the required devices exactly. Extra or missing devices cause failure (R01, R02, R03, R04, R05, R06, R07, R08, R09, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19, R20).