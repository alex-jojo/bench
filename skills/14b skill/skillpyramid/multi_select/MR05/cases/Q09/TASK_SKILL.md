# Setup Large Training Meeting Devices

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure meeting room devices for large training sessions (training=true, large_meeting=true) according to venue policy and historical evidence

## Possible Strategies
1. Enable core lighting/occupancy devices for large meetings
2. Enable lectern amplification for training sessions
3. Verify no extra devices are enabled

## Retrieved Lessons
- enable-main-lighting-and-door-occupancy-for-large-meetings: Enables devices a (Main lighting) and b (Door occupancy sign) when large_meeting=true
- multi-select-mr05-r14: Enables device e (Lectern amplification) when training=true, large_meeting=true, and breakout_groups=true (but breakout_groups is false in this case)

## Execution Checklist
1. Confirm large_meeting=true in initial observation
2. Enable device a (Main lighting) using enable_device("a")
3. Enable device b (Door occupancy sign) using enable_device("b")
4. Confirm training=true in initial observation
5. Enable device e (Lectern amplification) using enable_device("e")
6. Verify on-list contains exactly [a, b, e]
7. Call ready() to confirm room is ready

## Cautions
- Do not assume video conferencing (d) is needed without remote_attendees=true
- Do not enable shared whiteboard (f) without breakout_groups=true
- Ensure no extra devices are enabled beyond [a, b, e]
- Verify all device enables are permanent and cannot be undone

Current observations and environment feedback always override this skill.