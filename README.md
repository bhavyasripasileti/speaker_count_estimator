# Speaker Count Estimation

## Overview

This project estimates the number of unique speakers present in an audio recording using speaker diarization.

## Objective

Detect speaker changes and estimate the total number of speakers in an audio file.

## Features

* Speaker diarization using Pyannote Audio
* Speaker change detection
* Speaker count estimation
* JSON output generation
* Handles real-world speech recordings

## Technologies Used

* Python
* Pyannote Audio
* PyTorch
* Hugging Face

## Project Structure

speaker_count_estimation/

├── data/

├── output/

├── main.py

├── requirements.txt

├── README.md

└── .gitignore

## Sample Output

```json
{
    "speaker_count": 1
}
```

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Challenges Addressed

* Speaker segmentation
* Speaker identification
* Background noise handling
* Speaker count estimation

## Future Improvements

* Overlapping speech handling
* Real-time speaker tracking
* Speaker identification by name
