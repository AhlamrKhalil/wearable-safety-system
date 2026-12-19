# Week 2: 22-28 Nov 2026

### Activities

**23 Nov**
- Compared ML models from my DMML module for fall detection.
- Got mpremote working to run code from VS Code on the M5StickS3.
- Wrote and tested `read_imu.py` and merged it into main (PR #7).
- Looked into wearing the device on the wrist or the waist.

### Decisions
- Changed the Boot Option to "Only network setup" so mpremote can connect.
- ML and data collection plans are not final yet.

### Results
- `read_imu.py` worked. Z was about 1 g when still.
- The real sensor rate is still unknown.

### Problems
- Real tests can't be done with a USB cable.

### Next
- Write a script to record data and save it as CSV
- Decide where to wear the device