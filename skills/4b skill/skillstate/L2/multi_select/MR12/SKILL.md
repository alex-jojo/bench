# Devices That Should Be On

- **a** — Always ON.

- **b** — Always ON.

- **c** — When presentation is true, Include 'c' (Projector). When presentation is false, Skip 'c' (Projector).

- **d** — ON if remote_attendees is true. ON if presentation is true and breakout_groups is true. OFF if remote_attendees is false and (presentation is false or breakout_groups is false).

- **e** — ON if training is true and breakout_groups is false. ON if presentation is true and breakout_groups is false. OFF if training is true and breakout_groups is true. OFF if presentation is true and breakout_groups is true. Unresolved — Case R05: Presentation is true and breakout_groups is false, but 'e' is not included in the on-list. This contradicts the rule derived from MR12-011.

- **f** — When breakout_groups is true, Include 'f' (Shared whiteboard link). When breakout_groups is false, Skip 'f' (Shared whiteboard link).

- **x** — Always OFF. Unresolved — The evidence does not definitively resolve whether 'x' is required in any specific scenario beyond the cases where it was added but not rewarded, suggesting uncertainty about its conditional requirements.

- **y** — OFF if presentation is true. Unresolved — The decision for 'y' when 'presentation' is false is unresolved due to lack of explicit evidence in training cases.
