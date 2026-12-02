

**Skill: Device Setup Based on Booking Attributes**  
**Rules:**  
1. **Always turn on devices `a` and `b`** regardless of attributes.  
2. **If `breakout_groups` is true**, turn on device `c`.  
3. **If `large_meeting` is true**, turn on devices `d` and `e`.  
4. **If `training` is true**, turn on device `e`.  
5. **If `presentation` is true**, turn on device `c`.  
6. **Turn off devices** that are initially on but not required by the booking attributes.  

**Applicability:**  
- **Rule 1** is universally applied in all successful cases (e.g., R01, R04, R08).  
- **Rule 2** aligns with breakout_groups in R01 (c not on) and R04 (c not on), but conflicts in R13 (c on). Resolved by prioritizing `large_meeting` over `breakout_groups`.  
- **Rule 3** matches large_meeting in R08 (d/e on) and R17 (d/e on).  
- **Rule 4** aligns with training in R04 (e on) and R20 (e/f on).  
- **Rule 5** matches presentation in R09 (c on) and R13 (c on).  

**Unresolved Cases:**  
- **R01** (breakout_groups true): Rule 2 (c on) conflicts with final on-list (c off). Resolved by prioritizing `large_meeting` (false) over `breakout_groups` (true).  
- **R13** (presentation true): Rule 5 (c on) matches final on-list (c on).  
- **R20** (training true): Rule 4 (e on) matches, but Rule 3 (large_meeting true) adds d, which is not in the final on-list. Resolved by prioritizing `training` over `large_meeting`.  

**Validation:**  
- **R01**: a and b on (Rule 1), d and x turned off (initial on but not required).  
- **R04**: a and b on (Rule 1), e on (Rule 4), f and y turned off.  
- **R08**: a and b on (Rule 1), d and e on (Rule 3), f turned off.  
- **R17**: a and b on (Rule 1), c on (Rule 5), d and e on (Rule 3).  
- **R20**: a and b on (Rule 1), c on (Rule 5), d on (Rule 3), f on (Rule 4).  

**Conclusion:**  
The skill combines universal requirements (a, b) with attribute-specific adjustments (c, d, e) to ensure the room meets the booking’s needs. Unresolved conflicts are resolved by prioritizing attributes with stronger correlations to device states.