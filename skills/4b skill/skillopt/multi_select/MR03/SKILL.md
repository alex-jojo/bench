

Always enable devices 'a' (Main lighting) and 'b' (Door occupancy sign). [a, b -> always enable]
If training is true, enable device 'c' (Projector). [training -> enable c]
If presentation is true, enable device 'c' (Projector). [presentation -> enable c]
If (remote_attendees is true or breakout_groups is true or training is true), enable device 'd' (Video conferencing terminal). [remote_attendees or breakout_groups or training -> enable d]
If (training is true or presentation is true or large_meeting is true), enable device 'e' (Lectern amplification). [training or presentation or large_meeting -> enable e]
If breakout_groups is true, enable device 'f' (Shared whiteboard link). [breakout_groups -> enable f]
Do not enable devices 'x' (Background music) and 'y' (Decorative lights). [x, y -> never enable]

If (breakout_groups is true or presentation is true), enable device 'f' (Shared whiteboard link). [breakout_groups or presentation -> enable f]
