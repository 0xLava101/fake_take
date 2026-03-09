# FakeTake

FakeTake is a small experimental tool for manipulating image **EXIF metadata** using reusable **metadata profiles**.

The idea behind the tool is simple: instead of manually editing EXIF fields for every image, you define a **profile** (camera info, timestamps, GPS, etc.) and apply it directly to one or many images.

This project started as a **personal side experiment** while exploring image metadata handling and automation around `exiftool`.
It was mainly built for fun and learning purposes, and it is **not a finished or production-ready project**.

---

## Features

* Apply predefined **EXIF metadata profiles** to images
* Modify metadata using **ExifTool**
* Profile-based metadata management (JSON)
* Basic CLI interface
* Support for multiple image formats
* Structured and modular codebase

---

## How It Works

FakeTake loads a **profile file** describing metadata values, converts those values into EXIF tags, and applies them to a target image.

High level workflow:

1. Load profile JSON
2. Validate profile structure
3. Convert profile fields to EXIF tag groups
4. Execute `exiftool` to write metadata to the image

---

## Project Structure

```
FakeTake
│
├── fake_take.py
├── configs.py
│
├── modules
│   ├── core
│   │   └── faketake.py
│   │
│   ├── metadata
│   │   ├── metadata_reader.py
│   │   └── metadata_writer.py
│   │
│   └── profiles
│       ├── profile_loader.py
│       └── user_profile_model.py
│
├── Profiles
│   └── profile.json
│
└── utils
    ├── argument_parser.py
    └── console_manager.py
```

---

## Example Profile

Profiles are defined in JSON.

Example:

```json
{
  "ProfileName": "PixelCamera",
  "ProfileDescription": "Example profile for testing",
  "CameraData": {
    "Make": "Google",
    "Model": "Pixel 7"
  },
  "DateTimeData": {
    "DateTimeOriginal": "2023:05:10 14:32:11"
  },
  "GPSData": {
    "GPSLatitude": "30.0444",
    "GPSLongitude": "31.2357"
  }
}
```

---

## Usage

Basic usage:

```
python fake_take.py --profile profile.json --image example.jpg
```

Process a directory:

```
python fake_take.py --profile profile.json --images-path ./images
```


![Screenshot Image](images/screenshot.png)

---

## Requirements

* Python 3.10+
* `exiftool`
* Python packages from `requirements.txt`

Install dependencies:

```
pip install -r requirements.txt
```

---

## Important Notes

* The tool **edits the original files directly**.
* Always verify the output images using `exiftool` or another metadata viewer.
* This project is still experimental and some features are incomplete.

---

## Current Limitations

Some parts of the tool are still unfinished, including:

* Recursive directory processing
* Batch metadata writing improvements
* Better error handling
* Additional metadata groups
* Advanced profile validation

---

## Why This Exists

FakeTake started as a **small experiment while playing with EXIF metadata and automation using ExifTool**.

The goal was mainly to explore:

* EXIF metadata structures
* Profile-based metadata manipulation
* CLI tooling in Python
* Modular tool architecture

So the project is closer to a **learning project / playground** than a polished tool.

---

## Disclaimer

This tool should only be used on images you own or have permission to modify.
The author is not responsible for misuse.

---

## Author

Created by **0xLava**

Just a small side project built while experimenting with image metadata.
