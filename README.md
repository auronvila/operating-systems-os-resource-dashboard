  # System Monitor

A PySide6 desktop app with three usage charts and a running-process table.
The layout, chart helpers, and refresh timer are ready. Live data collection is
intentionally left as TODOs for the four teammates. The initial table and charts
are empty; they do not contain simulated measurements.

## Run

Using the existing virtual environment on macOS/Linux:

```sh
env/bin/python main.py
```

For a fresh checkout, create and activate a Python virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python main.py
```

The dependency versions match the existing project environment (Python 3.14).

## File ownership

| Teammate | File | Responsibility |
| --- | --- | --- |
| Processes | `processes.py` | Collect processes and fill the table: PID, name, user, status, CPU %, and RAM in MiB. |
| CPU | `cpu.py` | Measure total CPU usage and update the CPU chart. |
| RAM | `ram.py` | Measure physical memory usage and update the RAM chart. |
| Disk | `disk.py` | Choose a filesystem and chart its used storage space as a percentage. |

Each feature already has its own widget class and `refresh()` method. Keep the
class names and the no-argument `refresh()` interface so the dashboard can load
everyone's work without integration changes. Add feature-specific imports,
helpers, state, controls, and error handling in your own file.

## Shared infrastructure

- `main.py`: application entry point.
- `dashboard.py`: window layout and one timer that calls all four `refresh()`
  methods every 1,000 milliseconds.
- `chart.py`: reusable chart with a percentage label, elapsed-time axis, and
  history of the latest 60 samples. Chart features call
  `self.add_sample(percentage)` after collecting a measurement.
- `requirements.txt`: the three direct external dependencies.
- `examples/original_monitor.py`: your original CPU/RAM monitor, preserved as a
  working reference. Run it with `env/bin/python examples/original_monitor.py`.

Coordinate edits to shared files. Each teammate can implement their feature
entirely in their assigned file and run `main.py` while the other features remain
placeholders.

## Implementation notes

- CPU: use nonblocking measurements and initialize a baseline before reporting
  the first CPU percentage. Your original monitor demonstrates this pattern.
- RAM: the chart expects a percentage from 0 to 100.
- Disk: the scaffold defines usage as **storage capacity used**, not disk I/O
  speed or activity. Keep the monitored path and any path selector in `disk.py`.
- Processes: handle permission errors and processes disappearing between
  collection and display. Convert resident memory bytes to MiB using
  `bytes / (1024 * 1024)`. If showing process CPU percentages, preserve measurement
  state across refreshes so each value describes an interval.
- Refresh callbacks run on the GUI thread. Avoid `sleep()` and blocking sampling;
  use a worker for slow collection, with widget updates on the GUI thread.
- Import `psutil` in the feature files when you implement data collection.

For collaboration, use one branch per teammate, commit your assigned file, and
leave the virtual environment and IDE settings out of version control (covered
by `.gitignore`).
