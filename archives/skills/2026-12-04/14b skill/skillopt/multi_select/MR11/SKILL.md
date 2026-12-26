

## Policy Execution
1. For each device in the catalog, determine its required state (on/off) based on the booking attributes using the fixed setup policy.
2. Check all devices systematically, not just a subset, to ensure compliance with the policy.

## Systematic Adjustment
Iterate through every device in the catalog. If a device's current state does not match the policy-derived target state, adjust it. Only proceed to call `ready()` after all devices are correctly set.

## Incremental Adjustment
Make one device change at a time, then check the updated on-list to confirm the change. Only proceed to the next device after verifying the current state.

## Redundancy Avoidance
Do not re-toggle devices that are already in their target state, as this wastes calls and provides no reward.
