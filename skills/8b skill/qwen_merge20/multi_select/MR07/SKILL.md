

# Device Enablement Skill for Meeting Configurations

## Application Procedure
1. **Initialize** with all devices off.
2. **Enable devices** one at a time, following the conditional rules below.
3. **Confirm readiness** with `ready()` when the on-list matches the required devices exactly.
4. **Terminate** after 12 calls (including rejected ones).

## Conditional Rules

### **Device a (Main Lighting)**  
- **Always Required**: Enable for all bookings (confirmed in R01, R02, R04, R05, R07, R08, R10, R11, R13, R15, R16, R18, R19, R20).  
- **No Exceptions**: No attribute overrides this requirement.

### **Device b (Door Occupancy Sign)**  
- **Required When**:  
  - `large_meeting = true` (R02, R05, R06, R07, R08, R10, R12, R16, R18, R19, R20).  
  - `training = true` (R03, R04, R08, R10, R11, R15, R18).  
- **Unresolved**: May also be required for hybrid setups (R02), but not explicitly confirmed.

### **Device c (Projector)**  
- **Required When**:  
  - `presentation = true` (R02, R03, R06, R07, R08, R09, R12, R13, R15, R16, R18).  
  - `training = true` (R03, R04, R08, R10, R11, R15).  
- **Excluded When**: `presentation = false` and `training = false` (R01, R04, R19).

### **Device d (Video Conferencing Terminal)**  
- **Required When**:  
  - `remote_attendees = true` (R02, R04, R05, R07, R08, R09, R10, R13, R14, R15, R17, R18).  
- **Excluded When**: `remote_attendees = false` (R01, R03, R06, R11, R12, R16, R19, R20).

### **Device e (Lectern Amplification)**  
- **Required When**:  
  - `presentation = true` (R02, R03, R06, R07, R08, R09, R12, R13, R15, R16, R18).  
  - `training = true` (R03, R04, R08, R10, R11, R15).  
  - `breakout_groups = true` (R04, R08, R11, R15, R17).  
- **Unresolved**: May be redundant in breakout groups (R04, R15).

### **Device f (Shared Whiteboard Link)**  
- **Required When**:  
  - `breakout_groups = true` (R01, R04, R06, R08, R11, R15, R17, R20).  
  - `training = true` (R03, R04, R08, R10, R11, R15).  
- **Excluded When**: `breakout_groups = false` and `training = false` (R01, R02, R05, R06, R07, R09, R12, R16, R19).

### **Device x (Background Music)**  
- **Never Required**: No attribute or evidence supports its necessity (R01, R03, R05, R07, R08, R10, R12, R13, R16, R19).

### **Device y (Decorative Lights)**  
- **Never Required**: No attribute or evidence supports its necessity (R01, R03, R05, R07, R08, R10, R12, R13, R16, R19).

## Unresolved Cases
1. **Device b (Door Occupancy Sign)**:  
   - Unclear if required for non-large meetings (R03, R08, R10).  
   - May be required for hybrid setups (R02).  

2. **Device e (Lectern Amplification)**:  
   - Redundant in breakout groups? (R04, R15).  

3. **Device f (Shared Whiteboard Link)**:  
   - Required for training without breakout groups? (R03, R08).  

4. **Device c (Projector)**:  
   - Required for training without presentations? (R03, R08).  

## Policy Notes
- **No Attribute Overlap**: A device may be tied to up to two attributes (e.g., `large_meeting` and `training` for `a`).  
- **Reward Semantics**: A reward of 0 indicates the device is unnecessary (e.g., `c` in R01).  
- **Final Check**: The on-list must match the required devices exactly; extras or omissions cause failure.  

## Example Workflow
1. Enable `a` (Main Lighting) first.  
2. If `large_meeting = true`, enable `b` (Door Occupancy Sign).  
3. If `remote_attendees = true`, enable `d` (Video Conferencing Terminal).  
4. If `presentation = true`, enable `c` (Projector) and `e` (Lectern Amplification).  
5. If `breakout_groups = true`, enable `f` (Shared Whiteboard Link).  
6. Confirm readiness with `ready()`.  

This skill applies to all attribute combinations, prioritizing evidence-based rules and resolving conflicts via reward data.