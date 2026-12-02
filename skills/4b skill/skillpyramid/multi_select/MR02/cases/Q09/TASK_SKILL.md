# Room Setup Policy for Large Training Meeting

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for a large training meeting based on booking attributes (training: true, large_meeting: true) and fixed setup policy, ensuring required devices are on and others are off.

## Possible Strategies
1. Identify devices affected by training and large_meeting attributes.
2. Adjust device states to match policy requirements.
3. Confirm room readiness.

## Retrieved Lessons
- **room-setup-policy-booking-attributes**: Map devices to attributes (training, large_meeting).
- **multi-select-mr02-r08**: Training + large_meeting → devices a, b, d, e on.
- **multi-select-mr02-r09**: Large meeting → devices a, c, e on (but overridden by training policy).

## Execution Checklist
1. **Check current on-list**: Devices c, e, f, y are on.
2. **Required devices**:
   - **a**: On (training + large_meeting).
   - **b**: On (training).
   - **d**: On (large_meeting).
   - **e**: Already on (large_meeting).
3. **Non-required devices**:
   - **c**: Turn off (not required by training or large_meeting).
   - **f**: Turn off (not required by training or large_meeting).
   - **y**: Turn off (not required by training or large_meeting).
4. **Set devices**:
   - Turn on a, b, d if off.
   - Turn off c, f, y if on.
5. Call `ready()` after confirming all required devices are on and others are off.

## Cautions
- Assumes device mappings align with attribute combinations; verify device catalog for exact requirements.
- Policy overrides initial states if conflicts arise (e.g., device f is off despite being on initially).
- Always confirm final on-list matches policy after adjustments.