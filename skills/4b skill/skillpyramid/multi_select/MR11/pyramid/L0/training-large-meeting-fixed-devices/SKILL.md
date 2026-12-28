---
name: training-large-meeting-fixed-devices
description: |
  Enables main lighting, door occupancy sign, projector, and lectern amplification for training sessions with large meetings and no breakout groups.
---

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
```

```text
name: training-large-meeting-fixed-devices
description: Ensures main lighting, door occupancy sign, projector, and lectern amplification are enabled for training sessions with large meetings and no breakout groups.

# Training with Large Meeting Fixed Devices

## Purpose
Provides a reusable setup for training sessions with large meetings, ensuring essential devices are always enabled.

## When to Use
When training is true, large_meeting is true, and breakout_groups is false.

## Inputs / Expected Context
- training: true
- large_meeting: true
- breakout_groups: false

## Workflow
[reuse skill: training-large-meeting-fixed-devices | when: training=true and large_meeting=true and breakout_groups=false | provides: a, b, c, e]
