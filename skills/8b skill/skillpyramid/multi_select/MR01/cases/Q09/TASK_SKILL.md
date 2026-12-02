# Room Setup for Training and Large Meetings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Configure room devices for training and large meetings using attribute-driven rules, then explicitly disable non-essential devices.

## Possible Strategies
1. Activate devices required by training (a, b) and large_meeting (e) attributes
2. Deactivate devices not required by the policy (f, y)
3. Verify all required devices are on and others are off

## Retrieved Lessons
- **Training (true):** Devices `a` and `b` must be **on** (from multi-select-mr01-r04)
- **Large Meeting (true):** Device `e` must be **on** (from multi-select-mr01-r04)
- **Device `f` and `y`:** Explicitly turn them **off** despite initial states (from multi-select-mr01-r04)
- **Policy priority:** Training and large_meeting requirements override initial device states (from attribute-driven-device-configuration)

## Execution Checklist
- **Check current states:** Devices `c`, `e`, `f`, `y` are on
- **Activate device `a`:** Call `set_device("a", true)` if off
- **Activate device `b`:** Call `set_device("b", true)` if off
- **Deactivate device `f`:** Call `set_device("f", false)` if on
- **Deactivate device `y`:** Call `set_device("y", false)` if on
- **Verify final state:** 
  - Required devices `a`, `b`, `e` must be **on**
  - Non-essential devices `c`, `f`, `y` must be **off**
- **Call ready():** When all device states match policy requirements

## Cautions
- Policy rules may combine attributes in complex ways (e.g., training and large_meeting overlap)
- Starting device states may already match policy requirements
- Must verify all devices, not just those mentioned in the initial observation
- Explicitly disable `f` and `y` regardless of other attributes

Current observations and environment feedback always override this skill.