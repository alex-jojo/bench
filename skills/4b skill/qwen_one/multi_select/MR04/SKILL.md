

**Skill: Device Requirements Based on Booking Attributes**  
**Rules and Applicability:**  
1. **Always Enable:**  
   - `a` (Main lighting) and `b` (Door occupancy sign) are required in all cases.  

2. **Presentation:**  
   - Enable `d` (Video conferencing terminal) and `e` (Lectern amplification) if a presentation is planned.  

3. **Breakout Groups:**  
   - Enable `f` (Shared whiteboard link) if attendees will split into smaller groups.  

4. **Remote Attendees:**  
   - Enable `d` (Video conferencing terminal) if remote attendees are present.  

5. **Training Session:**  
   - Enable `c` (Projector) if the booking is a training session and there are no breakout groups, **but only if a presentation is planned**.  

**Unresolved Alternatives:**  
- **`c` (Projector):** Conflicting evidence exists. In R01 (training, presentation, breakout groups), `c` is not enabled, but in R02 (training, presentation, remote attendees), `c` is enabled. This suggests `c` may be required only when remote attendees are present and breakout groups are absent.  
- **`x` (Background music) and `y` (Decorative lights):** These are enabled in some cases (e.g., R10, R11, R17) but not consistently, likely dependent on additional context not fully captured in the factors.  

**Cited Trajectories:**  
- **R01:** Training, presentation, breakout groups → `a, b, d, f`.  
- **R02:** Training, presentation, remote attendees → `a, b, c, d`.  
- **R05:** Training, breakout groups → `a, b, d, e, f`.  
- **R15:** Training, presentation, remote attendees → `a, b, c, d, e, f`.  
- **R16:** Training, presentation → `a, b, d, e`.  

**Conclusion:**  
The skill combines consistent requirements (`a`, `b`, `d`, `f`) with conditional additions based on attributes. `c` is applied selectively when training and no breakout groups are present, and remote attendees are present. Unresolved cases like `x` and `y` require further context.