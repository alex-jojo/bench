# Devices That Should Be On

- **a** — Always ON.

- **b** — When training is true or large_meeting is true, Include 'b' (door occupancy sign) when required by the booking attributes. This is supported by cases where training or large_meeting attributes are true, as 'b' is consistently enabled in these scenarios with first-use rewards of 1 (required). When training is false and large_meeting is false, Skip 'b' (door occupancy sign) when neither training nor large_meeting attributes are true. This is supported by cases where both attributes are false, as 'b' is not enabled and first-use rewards are 0 (unnecessary).

- **c** — ON if presentation is true. OFF if presentation is false.

- **d** — ON if training is true and breakout_groups is true. ON if remote_attendees is true. ON if training is true and remote_attendees is true. ON if large_meeting is true and (training is true or remote_attendees is true). Unresolved — Conflicting evidence in cases where large_meeting is true without training or remote_attendees, but 'd' was enabled in some scenarios with zero reward.

- **e** — When breakout_groups is true, Include e (Lectern amplification). When breakout_groups is false, Skip e (Lectern amplification). Unresolved — Conflicting evidence in MR09-011 suggests 'e' is required under training, remote_attendees, and presentation, but case outcomes show 'e' is not always enabled when breakout_groups are true.

- **f** — When breakout_groups is true, Include 'f' (Shared whiteboard link). When breakout_groups is false, Skip 'f' (Shared whiteboard link). Unresolved — Case R02 shows breakout_groups is true but 'f' is not included, conflicting with the rule.

- **x** — OFF if large_meeting is true and remote_attendees is true and training is false and presentation is false and breakout_groups is true. OFF if large_meeting is true and remote_attendees is true and training is false and presentation is false and breakout_groups is false. OFF if large_meeting is true and remote_attendees is true and training is false and presentation is true and breakout_groups is true. OFF if large_meeting is true and remote_attendees is true and training is false and presentation is true and breakout_groups is false. OFF if large_meeting is true and remote_attendees is true and training is true and presentation is false and breakout_groups is true. OFF if large_meeting is true and remote_attendees is true and training is true and presentation is false and breakout_groups is false. OFF if large_meeting is true and remote_attendees is true and training is true and presentation is true and breakout_groups is true. OFF if large_meeting is true and remote_attendees is true and training is true and presentation is true and breakout_groups is false. Unresolved — The rule for device 'x' conflicts with the skill's claim that it is mandatory for large meetings, but the training data shows it is not required in several large meeting scenarios. The skill's statement is set aside in favor of the training evidence.

- **y** — Include y (Decorative lights).
