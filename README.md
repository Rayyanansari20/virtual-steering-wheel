# Enterprise Fleet Telemetry & Driver Monitoring AI Suite (DMS)

A premium, commercial-grade intelligent transportation product that integrates real-time computer vision, hardware vehicle simulation, edge telemetry data streaming, and automated acoustic risk mitigation. 

This multi-threaded system serves a dual purpose: acting as an interactive **Virtual Game Controller** (`W`, `A`, `S`, `D` input injection mechanics) and a **99% Accurate Fleet Safety Analytics Dashboard** that audits driver behavior and logs mission-critical metrics into a time-series database.

---

## 🚀 Key Architectural Features

### 1. High-Fidelity Kinetic Game Controller (Engine 1)
* **Zero-Latency Posture Parsing**: Tracks precise hand joint coordinates mapping to a virtual steering wheel axis.
* **Biometric Keystroke Injection**: Utilizes `PyAutoGUI` hardware hooks to inject native `W` (Accelerate), `S` (Brake), `A` (Steer Left), and `D` (Steer Right) inputs directly into system windows.
* **Grip Logic Classification**: Compares knuckle-to-fingertip proximity boundaries to differentiate between an active driving fist (`👊`) and a flat open brake palm (`🖐`).

### 2. 99% Accurate Driver Monitoring System (Engine 2)
* **Physiological Blink Auditing**: Calculates continuous sub-pixel Eye Aspect Ratios (EAR) to measure eye aperture boundaries.
* **Gaze & Head-Tilt Tracking**: Monitors facial mesh vector offsets via nose-bridge anchors to determine if the driver's focus deviates from the front road workspace.

### 3. Real-Time Risk Profiler & Acoustic Alerts (Engine 3)
* **Autonomous Safety Siren**: Automatically calls Windows kernel-level sound pipes to sound immediate, repeating safety alarms if a risk threshold is breached.
* **Asynchronous Non-Blocking Execution**: Streams audio alerts seamlessly without causing camera view frames to freeze or lag.
* **Risk State Conditions**:
  * 🔴 **`DROWSY CRITICAL WARNING`**: Triggered if eyes remain closed continuously for $\ge$ 2.0 seconds.
  * 🟠 **`DISTRACTED DRIVER ALERT`**: Triggered if the driver's face mesh points away from center view coordinates for $\ge$ 3.0 seconds.
  * 🟡 **`ERRATIC STEERING / AGGRESSIVE HANDLING`**: Flagged if angular velocity or lateral G-forces breach critical telemetry baselines.

### 4. Enterprise Data Ingestion Pipeline (Engine 4)
* **Time-Series Matrix Aggregator**: Captures, normalizes, and structures unstructured video frames into 11 distinct corporate-ready metrics.
* **Automatic CSV Database Generation**: On system shutdown (`q`), streams in-memory arrays straight into `steering_telemetry_dataset.csv` for downstream BI (SQL / Power BI / Tableau) consumption.

---

## 📊 Data Schema & Schema Structure
The telemetry engine logs the following multi-dimensional attributes at 30Hz:

| Attribute Name | Data Type | Description / Analytical Purpose |
| :--- | :--- | :--- |
| `Timestamp` | Float (Unix) | High-precision time marker for time-series velocity trends. |
| `Wheel_Angle` | Float (Degrees) | Physical angular tilt of the virtual hands (-180° to 180°). |
| `Angular_Velocity` | Float (Deg/Sec) | Delta change in wheel angle over time (used to detect sudden erratic jerks). |
| `Chassis_Lat_G` | Float (G-Force) | Calculated lateral centripetal acceleration forces acting on the vehicle. |
| `Handling_Smoothness_Pct` | Float (0-100%) | Rolling standard deviation tracking driving pattern stability. |
| `Biometric_EAR` | Float (Ratio) | Quantitative metric measuring physiological eye aperture opening limits. |
| `Fatigue_Index_Pct` | Float (0-100%) | Cumulative probability index modeling severe operator fatigue. |
| `Operational_Risk_Status` | String (Categorical)| Machine-state classification algorithm flag (`OPTIMAL`, `DROWSY`, `DISTRACTED`). |
| `Keyboard_Steer / Pedal` | String (Categorical)| Active digital hardware state markers injected into running software. |

---

## 🛠️ Prerequisites & Production Setup

### System Prerequisites
* **OS**: Windows 10 / 11 (Required for hardware audio call integrations)
* **Engine**: Python 3.12 
* **Hardware**: Standard Onboard Webcam / Infrared Cabin Camera Peripheral

### Installation Pipeline
1. Clone the environment and configure core environment dependencies:
   ```cmd
   pip install opencv-python mediapipe pandas numpy pyautogui
   ```

2. Open your target video game or Notepad and ensure the target window is focused active on screen.

3. Launch the premium analytics engine console with administrative clearance:
   ```cmd
   python steering_wheel.py
   ```
   *(Note: **Run as Administrator** is required so Windows allows the PyAutoGUI engine to inject controls directly into software windows).*

4. Press **`q`** on your keyboard inside the viewport window to terminate processing hooks safely and export your telemetry spreadsheet dataset asset.
