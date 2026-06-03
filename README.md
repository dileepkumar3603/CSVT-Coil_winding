# Coil Winding Machine HMI

## Overview

This project is a Python-based Human Machine Interface (HMI) developed for a semi-automatic Coil Winding Machine.

The application allows operators to enter coil winding job parameters, monitor machine status, and store completed job records in a local database for future reference.

The machine hardware is controlled separately through an Arduino-based system. This application acts as the operator interface and production data management system.

---

## Features

### Job Parameter Entry

Operators can enter:

- Bobbin Length (mm)
- Wire Diameter (µm)
- Target Turns
- Operator Name
- Batch Number

---

### Machine Status Monitoring

Displays:

- Current Turns
- Target Turns
- Remaining Turns
- Progress Percentage
- Machine Status

Machine status includes:

- IDLE
- RUNNING
- STOPPED
- COMPLETED

---

### Production History

Completed jobs are automatically stored in a local SQLite database.

Stored information:

- Date & Time
- Bobbin Length
- Wire Diameter
- Target Turns
- Actual Turns
- Operator Name
- Batch Number
- Job Status

The History screen allows operators to view previously completed jobs.

---

### Touchscreen Support

The interface is designed for touchscreen operation.

Features include:

- Large touch buttons
- On-screen numeric keypad
- Simple operator workflow
- Industrial HMI-style layout

---

## Technology Stack

### Programming Language

- Python 3.12

### GUI Framework

- PyQt6

### Database

- SQLite

### Hardware Interface

- Arduino (planned integration)

---

## Project Structure

```text
CoilWindingProject/
│
├── main.py
├── database.py
├── history_window.py
├── keypad.py
├── coil_winding.db
├── README.md
│
└── venv/
```

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd CoilWindingProject
```

### 2. Create Virtual Environment

```bash
py -3.12 -m venv venv
```

### 3. Activate Virtual Environment

PowerShell:

```powershell
venv\Scripts\activate
```

If execution policy blocks activation:

```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then activate again:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install PyQt6
```

### 5. Run Application

```bash
python main.py
```

---

## Workflow

1. Enter Bobbin Length
2. Enter Wire Diameter
3. Enter Target Turns
4. Enter Operator Name
5. Enter Batch Number
6. Press START
7. Monitor winding progress
8. Job automatically saves when completed
9. View previous jobs using HISTORY

---

## Database

The application uses SQLite for local storage.

Database file:

```text
coil_winding.db
```

Table:

```sql
jobs
```

Columns:

| Column | Type |
|----------|----------|
| id | INTEGER |
| date_time | TEXT |
| bobbin_length | REAL |
| wire_diameter | REAL |
| target_turns | INTEGER |
| actual_turns | INTEGER |
| operator_name | TEXT |
| batch_number | TEXT |
| status | TEXT |

---

## Future Enhancements

- Arduino Serial Communication
- Real-time Turn Counter Integration
- User Authentication
- Production Reports
- CSV Export
- Touchscreen Full Keyboard
- Operator Login System
- Alarm and Error Logging
- Multi-language Support

---

## Current Status

Version: Prototype

Implemented:

- GUI Interface
- SQLite Database
- Job History
- Progress Tracking
- Validation Checks
- Touch-Friendly Controls

Planned:

- Arduino Integration
- Industrial Touch Keyboard
- Production Reporting

---

## Author

Developed as part of an Industrial Coil Winding Machine Automation Project.
