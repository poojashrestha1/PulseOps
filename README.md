# PulseOps — System Monitoring and Alerting Tool

PulseOps is a lightweight, Python-based system monitoring tool
that collects system resource metrics, evaluates system health,
and generates threshold-based alerts in real time.

The project focuses on system observability, reliability,
fault tolerance, and modular software development.

## Features

- System information and resource capacity snapshot
- Continuous CPU, memory, and disk utilization monitoring
- Configurable utilization thresholds through Python dictionaries
- System health classification
- Detection of consecutive critical readings
- Alert deduplication
- Automatic recovery detection
- Graceful degradation when metrics are unavailable
- Error logging
- Graceful shutdown using Ctrl+C
- Command-line interface (CLI) support
- Single-run and continuous monitoring modes
- Configurable monitoring interval
- Command-line input validation

## Technology Stack

- Python 3.10+
- psutil
- Python logging module
- Git
- argparse 

## Project Structure

```text
pulseops/
├── main.py
├── collector.py
├── alerts.py
├── monitor.py
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Application initialization, startup snapshot, and logging configuration |
| `collector.py` | System metric collection, formatting, and collection error handling |
| `alerts.py` | Metric validation, threshold evaluation, and system health classification |
| `monitor.py` | Continuous monitoring, alert management, and recovery detection |

## Application Architecture

```mermaid
flowchart TD
    A[main.py] --> B[Parse CLI Arguments]
    B --> C[Validate Arguments]
    C --> D[Startup Snapshot]
    D --> E{Watch Mode Enabled?}
    E -->|No| F[Exit Application]
    E -->|Yes| G[monitor.py]
    G --> H[collector.py]
    H --> I[Collect System Metrics]
    I --> J[alerts.py]
    J --> K[Evaluate System Health]
    K --> L[Alert and Recovery Management]
    L --> M[Display Results]
    M --> N[Wait Configured Interval]
    N --> G
    H --> O[Collection Error Logs]
```

## Installation

### 1. Navigate to the project directory

```bash
cd pulseops
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

macOS/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application



### Single-run Mode

Display the initial system snapshot and exit.

```bash
python main.py
```

### Continuous Monitoring Mode

Monitor system resources at the default interval of 5 seconds.

```bash
python main.py --watch
```

### Custom Monitoring Interval

Specify a custom monitoring interval in seconds.

```bash
python main.py --watch --interval 10
```

### Help

Display available command-line arguments.

```bash
python main.py --help
```

### CLI Arguments

| Argument | Description | Default |
|---|---|---|
| `--watch` | Enable continuous monitoring | False |
| `--interval` | Monitoring interval in seconds | 5 |
| `--help` | Display usage instructions | N/A |

The monitoring interval must be a positive integer.

Press `Ctrl+C` to stop continuous monitoring gracefully.

## Monitoring Workflow

On startup, PulseOps displays:

- Hostname
- Operating system
- Timestamp
- Total and used memory
- Total and used disk capacity
- Memory and disk utilization
- System uptime

After initialization, PulseOps continuously collects CPU,
memory, and disk utilization and evaluates overall system health.

Detailed capacity information represents the startup snapshot,
while utilization percentages are refreshed during monitoring.

## Threshold Configuration

Thresholds are defined in `alerts.py`.

| Metric | Warning | Critical |
|---|---:|---:|
| CPU | 70% | 90% |
| Memory | 75% | 90% |
| Disk | 80% | 95% |

Threshold values are inclusive.

## System Health Classification

| Status | Description |
|---|---|
| HEALTHY | All monitored metrics are below warning thresholds |
| WARNING | At least one metric reaches its warning threshold, with no critical or unknown metrics |
| CRITICAL | At least one metric reaches its critical threshold |
| UNKNOWN | At least one required metric is unavailable or invalid, with no critical metrics |

### Severity Precedence

```text
CRITICAL > UNKNOWN > WARNING > HEALTHY
```

Unavailable metrics are never silently classified as healthy.

## Alert Lifecycle

PulseOps uses stateful alert management to reduce unnecessary
notifications caused by temporary resource utilization spikes.

### Alert Activation

An alert is triggered after three consecutive CRITICAL system
health evaluations.

### Alert Deduplication

Once an alert is active, subsequent critical readings do not
generate duplicate alert notifications.

### Recovery

An active alert is resolved only when the overall system
status returns to HEALTHY.

WARNING and UNKNOWN readings do not resolve an active alert.

### Counter Management

Before alert activation, any non-critical reading resets
the consecutive critical reading counter.

During an active incident, additional critical readings
increment the counter, while WARNING and UNKNOWN readings
preserve it.

The counter resets when the system recovers.

## Example Output

```text
=================================
     PULSEOPS SYSTEM MONITOR
=================================

Hostname: Mac
OS: Darwin
Timestamp: 2026-12-23 18:30:00

Initial Memory Status:
 Total: 16.00 GiB
 Used: 8.00 GiB
 Usage: 50.00%

Initial Disk Status:
 Total: 256.00 GiB
 Used: 120.00 GiB
 Usage: 46.88%

Uptime: 12h 35m

PulseOps monitoring started.
Monitoring interval: 5 seconds

----------------------------------------
Timestamp: 2026-12-23 18:30:05
CPU: 95.0%
Memory: 50.0%
Disk: 46.88%
System Status: CRITICAL
Critical Reading Count: 1
Alert Active: False

----------------------------------------
Timestamp: 2026-12-23 18:30:10
CPU: 96.0%
Memory: 50.0%
Disk: 46.88%
System Status: CRITICAL
Critical Reading Count: 2
Alert Active: False

----------------------------------------
Timestamp: 2026-12-23 18:30:15
CPU: 98.0%
Memory: 50.0%
Disk: 46.88%
System Status: CRITICAL
ALERT: System is in a critical state.
Critical Reading Count: 3
Alert Active: True

----------------------------------------
Timestamp: 2026-12-23 18:30:20
CPU: 25.0%
Memory: 50.0%
Disk: 46.88%
System Status: HEALTHY
RECOVERY: System has returned to a healthy state.
Critical Reading Count: 0
Alert Active: False
```

## Fault Tolerance

PulseOps handles metric collection failures independently.

If a metric cannot be collected:

1. The collection error is logged.
2. The collector returns `None` for the unavailable metric.
3. The evaluator classifies the metric as UNKNOWN.
4. Monitoring continues for the remaining metrics.

This prevents an individual metric collection failure from
interrupting the entire monitoring process.

## Logging

Metric collection errors are recorded in `pulseops.log`.

Example:

```text
2026-12-23 18:30:00 - collector - ERROR - Collection failed: ...
```

## Graceful Shutdown

Press `Ctrl+C` to stop monitoring.

```text
Monitoring stopped gracefully.
```

## Engineering Principles

- Separation of concerns
- Single responsibility principle
- Defensive programming
- Dependency injection
- Configuration-driven evaluation
- Fault isolation
- Graceful degradation
- Stateful alert management
- Alert debouncing and deduplication

## Current Limitations

- Monitors only the local machine.
- Thresholds are configured directly in Python.
- Historical metrics are not persisted.
- Alert state resets when the application restarts.
- Alert and recovery notifications are displayed in the terminal.
- Sampling intervals include minor processing overhead.
- Non-blocking CPU collection requires an initial sampling period
  for a meaningful first reading.

