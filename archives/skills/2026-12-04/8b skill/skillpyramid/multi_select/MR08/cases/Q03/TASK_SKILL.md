# Device Configuration for Breakout Groups and Presentation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Configure the room for a meeting with breakout groups and a presentation, ensuring required devices are on and others are off based on the fixed setup policy.  

## Possible Strategies  
1. **Identify Required Devices**:  
   - For `breakout_groups` true: Ensure devices **a**, **b**, and **f** are on.  
   - Turn off devices **d** and **x** (if initially on).  
   - Leave devices **e** as-is unless explicitly required.  
2. **Adjust Initial States**:  
   - Check the initial on-list and modify devices to match the target configuration.  
3. **Confirm Readiness**:  
   - Call `ready()` only when all required devices are on and others are off.  

## Retrieved Lessons  
- **multi-select-mr08-r01**: When `breakout_groups` is true, **a**, **b**, and **f** must be on; **d** and **x** must be off.  
- **multi-select-mr08-r13**: Training and breakout groups require **b**, **d**, **e** to be on, but training is false here.  
- **multi-select-mr08-r02**: Large meetings and breakout groups require **c**, **e**, **f** on and **a**, **d**, **x** off, but large_meeting is false.  

## Execution Checklist  
1. **Check Initial State**:  
   - Confirm devices **a**, **b**, **d**, **e** are on (from initial observation).  
   - Verify **f** and **x** are off (if not explicitly listed in the on-list).  
2. **Adjust Devices**:  
   - **Turn off device d** (initially on) to match the target state.  
   - **Turn on device f** (initially off) to meet breakout group requirements.  
   - **Turn off device x** (if on) as per breakout group policy.  
3. **Final Verification**:  
   - Ensure **a**, **b**, **f** are on.  
   - Confirm **d**, **x** are off.  
   - Leave **e** as-is unless additional rules apply.  
4. **Call ready()**:  
   - Execute `ready()` only after all required devices are on and others are off.  

## Cautions  
- **Unresolved Ambiguity**: Device **e**’s state is not explicitly governed by the current attributes (breakout_groups and presentation). If it remains on, ensure no other rules require it to be off.  
- **Policy Limitations**: This skill assumes no interaction with `training` or `large_meeting` attributes, which are false in this case.  
- **Device x**: If **x** is not listed in the initial on-list, it may already be off. Verify its state before taking action.  

Current observations and environment feedback always override this skill.