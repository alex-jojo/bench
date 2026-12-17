

### Skill: Device Configuration Rules Based on Meeting Attributes

**Supported Rules**  
1. **Always Required**:  
   - `a` (Main lighting) and `b` (Door occupancy sign) are **always enabled** regardless of other attributes.  
   - *Evidence*: All trajectories (R01–R20) enabled `a` and `b` successfully.  

2. **Remote Attendees**:  
   - `d` (Video conferencing terminal) is required **if** `remote_attendees` is true.  
   - *Evidence*: Enabled in R01, R02, R04, R05, R07, R08, R14, R17, R19, R20.  

3. **Presentation**:  
   - `c` (Projector) is required **if** `presentation` is true **and** `remote_attendees` is false.  
   - `e` (Lectern amplification) is required **if** `presentation` is true **and** `remote_attendees` is true.  
   - *Evidence*:  
     - `c` enabled in R03 (no remote, presentation), R05 (remote, presentation), R12 (no remote, presentation).  
     - `e` enabled in R04 (remote, presentation), R08 (remote, no presentation).  

4. **Training & Breakout Groups**:  
   - `f` (Shared whiteboard link) is required **if** `training` is true **and** `breakout_groups` is true.  
   - *Evidence*: Enabled in R02 (training, breakout), R05 (training, breakout).  
   - *Counterexample*: R05 (training, breakout, remote) did not enable `f` but succeeded. **Unresolved**: May depend on additional factors.  

5. **Optional Devices**:  
   - `x` (Background music) and `y` (Decorative lights) are **not required** in most cases.  
   - *Evidence*: Enabled in R01, R07, R09, R11, R20 (but task success varied).  

---

**Unresolved Alternatives**  
- **Training with Breakout Groups**:  
  - R05 (training, breakout, remote) did not enable `f` but succeeded.  
  - R02 (training, breakout, no remote) enabled `f`.  
  - **Possibility**: `f` is required only when `breakout_groups` is true **and** `remote_attendees` is false.  

- **Presentation with Remote Attendees**:  
  - R08 (presentation, remote, no breakout) enabled `e` but not `c`.  
  - R04 (presentation, remote, breakout) enabled both `c` and `e`.  
  - **Possibility**: `c` is optional if `e` is enabled (e.g., for audio-visual integration).  

---

**Implementation Guidance**  
- Enable `a` and `b` first.  
- Add `d` if `remote_attendees` is true.  
- Add `c` if `presentation` is true and `remote_attendees` is false.  
- Add `e` if `presentation` is true and `remote_attendees` is true.  
- Add `f` if `training` and `breakout_groups` are true (but verify against counterexamples).  
- Avoid `x` and `y` unless explicitly needed.  

**Note**: Some cases (e.g., R05) may require exceptions or additional context. Use the rules as a baseline and adjust based on task outcomes.