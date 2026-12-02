# Meeting Room Configuration with Breakout Groups and Presentation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Ensure all required devices are on and unnecessary devices are off for a meeting with breakout groups and a presentation.  

## Possible Strategies  
1. Verify booking attributes: `breakout_groups: true`, `presentation: true`  
2. Apply device rules for breakout groups:  
   - Ensure devices **a** and **b** are on (already on in initial observation)  
   - Ensure device **y** is off (not in initial on-list)  
3. Handle presentation requirements:  
   - Confirm device **a** is on (already satisfied)  
4. Confirm all other devices are off unless required by policy  

## Retrieved Lessons  
- **activate-a-b-deactivate-y**: For breakout groups, ensure **a** and **b** are on, **y** is off.  
- **multi-select-mr10-r13**: Presentation requires **a** to be on, which is already satisfied.  
- **configure-training-breakout-groups**: Breakout groups require **a** and **b** to be on, which aligns with the initial state.  

## Execution Checklist  
1. **Check initial on-list**: Devices **a**, **b**, **d**, **e** are on.  
2. **Verify breakout groups**:  
   - Confirm **a** and **b** are on ✅  
   - Confirm **y** is off ✅ (not in on-list)  
3. **Verify presentation**:  
   - Confirm **a** is on ✅  
4. **Check other devices**:  
   - Ensure no unnecessary devices are on (e.g., **d**, **e** may be required for breakout groups).  
5. **Call `ready()`**: All required devices are on, others are off.  

## Cautions  
- The initial state may already match the target configuration.  
- Presentation requirements might implicitly require additional devices (e.g., **a** is explicitly needed).  
- Overlapping attribute conditions (e.g., breakout groups + presentation) must follow explicit policy rules.  

Current observations and environment feedback always override this skill.