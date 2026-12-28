

always enable_device(a)
label: lighting_required

if (presentation is true or remote_attendees is true or breakout_groups is true) then enable_device(d)
precedence: 1
label: video_conferencing_required

Never enable y (Decorative lights) or x (Background music) under any condition.

if (presentation is true and breakout_groups is true) then enable_device(f)
precedence: 3
label: whiteboard_required
