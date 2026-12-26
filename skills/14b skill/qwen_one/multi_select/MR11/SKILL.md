

### Reusable Skill for Device Selection

**Supported Rules:**

1. **Always Enable Main Lighting (a) and Door Occupancy Sign (b):**  
   These are consistently required in all successful cases, regardless of other attributes.

2. **Enable Video Conferencing Terminal (d) if Remote Attendees (remote_attendees = true):**  
   Observed in successful cases where remote_attendees is true (e.g., R02, R04, R05, R06, R18). Failure to enable `d` when needed (e.g., R17) results in failure.

3. **Enable Projector (c) if Presentation (presentation = true):**  
   Enabled in cases with a presentation (e.g., R02, R04, R09, R14). Exceptions like R01 (failed) suggest enabling `c` is critical for presentations.

4. **Enable Shared Whiteboard Link (f) if Breakout Groups (breakout_groups = true):**  
   Required in all successful cases with breakout_groups (e.g., R05, R06, R07, R10, R12). Failure to enable `f` in such cases (e.g., R16) leads to failure.

5. **Enable Lectern Amplification (e) if Training (training = true):**  
   Enabled in training sessions (e.g., R10, R12, R18). However, some successful training cases (e.g., R05) did not enable `e`, suggesting this rule may have exceptions or require further validation.

---

**Unresolved Alternatives:**

- **Lectern Amplification (e):**  
  Its necessity for training is unclear. While enabled in some training cases (e.g., R18), others (e.g., R05) succeeded without it. This may depend on additional factors not captured in the attributes.

- **Background Music (x) and Decorative Lights (y):**  
  These are never required in successful cases and are often enabled in failures (e.g., R01, R11, R13), suggesting they should be excluded unless explicitly required.

---

**Application Example:**  
For a request with `remote_attendees = true`, `presentation = true`, and `breakout_groups = false`:  
- Enable **a, b, c, d**.  
- Exclude **e, f, x, y**.  

**Citations:**  
- R02 (remote_attendees + presentation → a, b, c, d).  
- R04 (remote_attendees + presentation → a, b, c, d).  
- R05 (breakout_groups → f).  
- R07 (breakout_groups → f).  
- R18 (training + remote_attendees → e).  

**Note:** Training-related devices (e) may require further validation due to inconsistent usage in successful cases.