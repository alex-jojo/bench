

### Infer the target for every device
For each catalog device, retain the constant rules and Boolean truth tables over at most two booking attributes that fit all known labels. Apply failed-configuration exclusions to combinations of surviving device rules, not as labels for individual devices. Evaluate the surviving combinations for the current booking. A device's setting is established if every surviving combination gives it the same value, even if its exact rule remains uncertain. If they disagree, look for distinguishing evidence in the supplied references and distinguish any remaining assumption from a confirmed setting. The live starting state is not evidence of the target.

### Extract evidence from historical attempts
Group episodes by the five booking attributes, not by starting switch state. A successful final on-list gives the target for every catalog device: listed devices are on, and all others are off. Replay each episode from its starting state. A reward of 1 proves the resulting setting is the target for that device. A reward of 0 on the device's first successful flip away from its starting setting, before any credit for that device, proves its starting setting was correct. Do not infer a setting from a no-op, rejection, later toggle, submission reward, or hidden reward. A failed graded submission rules out only that complete configuration for the booking. If the only changes were credited corrections and all were preserved, at least one untouched device was wrong, but the failure does not say which one.

### Verify the full room before submitting
Compare the target on-list with the latest complete on-list as sets. Check for both missing required devices and extra devices that should be off, including switches you have not touched. Change only mismatches, one switch at a time, and read the updated on-list after each call. Reserve one call for `ready` and submit only when the lists match exactly. If they already match at the start, call `ready` immediately. Tool acceptance confirms the operation or submission, not that the room matches the policy.

- If a successful episode matches all five attributes of the current booking, use its final on-list directly as the target; no rule fitting is needed.
