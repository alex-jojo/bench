

```markdown
# Device Requirements for Meeting Booking

## Application Procedure
1. **Enable devices** one at a time using `enable_device(device)`.  
2. **Check immediate reward** after each enable to confirm correctness.  
3. **Confirm readiness** by calling `ready()` once the on-list contains exactly the required devices.  
4. **Avoid extra/missing devices** to ensure task success.  

---

## Conditional Rules

### **Main Lighting (a)**  
- **Required** if:  
  - `training = true` (R01, R02, R07, R09, R13, R15, R16, R18, R19)  
  - `large_meeting = true` (R04, R08, R12, R14, R19, R20)  
  - `remote_attendees = false` (R01, R02, R06, R09, R15, R16)  
- **Always required** for in-person meetings (R13, R18).  

### **Door Occupancy Sign (b)**  
- **Required** if:  
  - `large_meeting = true` (R04, R08, R12, R14, R19, R20)  
  - `remote_attendees = false` (R01, R02, R06, R09, R15, R16)  
  - `training = true` (R01, R02, R09, R15, R16)  
- **Unresolved**: Enabled in R06 (large_meeting = true) but task failed, suggesting it may not always be required.  

### **Projector (c)**  
- **Required** if:  
  - `presentation = true` (R03, R05, R07, R09, R11, R14, R19)  
- **Excluded**: Not needed for non-presentation scenarios (R01, R06, R10).  

### **Video Conferencing Terminal (d)**  
- **Required** if:  
  - `remote_attendees = true` (R03, R04, R05, R09, R11, R12, R13, R16, R18, R19, R20)  
- **Excluded**: Not needed for in-person-only meetings (R01, R02, R06, R10).  

### **Lectern Amplification (e)**  
- **Required** if:  
  - `training = true` and `large_meeting = true` (R04, R05, R09, R11, R17, R20)  
- **Unresolved**: Enabled in R06 (large_meeting = true) but task failed, possibly due to other devices.  

### **Shared Whiteboard Link (f)**  
- **Required** if:  
  - `breakout_groups = true` (R01, R02, R07, R08, R10, R15, R16)  
- **Excluded**: Not needed for non-breakout scenarios (R03, R06, R12).  

---

## Unresolved Cases

1. **Main Lighting (a)**:  
   - **Always required** (R13, R18) vs. **context-dependent** (R01, R02).  
   - **Uncertainty**: Whether it’s required for non-training/large-meeting in-person meetings (R06).  

2. **Door Occupancy Sign (b)**:  
   - **Required for large_meeting** (R04, R08) but **excluded in R06** despite large_meeting = true.  
   - **Uncertainty**: Whether it’s a default for all in-person meetings or tied to specific attributes.  

3. **Lectern Amplification (e)**:  
   - **Required for training + large_meeting** (R04, R05) but **excluded in R06** despite large_meeting = true.  
   - **Uncertainty**: Whether it’s required for large_meeting alone or only when combined with training.  

4. **Background Music (x)** and **Decorative Lights (y)**:  
   - **Not required** in any recorded cases (R01, R03, R06, R10, R12, R18).  

---

## Policy Notes
- **Device requirements are attribute-based** (up to two attributes per device).  
- **Always required** devices (e.g., `a`, `d`) are tied to specific conditions, not names.  
- **Exclusions** are confirmed by reward feedback (e.g., `c` in R06).  
- **Conflicts** between rules are resolved by attribute-specific conditions, not device names.  

## Final Guidance
Enable devices based on the above rules. If uncertain, prioritize attributes explicitly tied to the request (e.g., `training`, `breakout_groups`). Avoid enabling unlisted devices unless their necessity is confirmed by the request.  
```