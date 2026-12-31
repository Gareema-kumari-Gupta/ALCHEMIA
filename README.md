# ALCHEMIA

ALCHEMIA is a webcam-based, hand-gesture-controlled visual experience. It uses MediaPipe to track one hand, OpenCV to display the camera feed and composite transparent artwork, and procedural particles to represent fire, water, and air.

The project is organized as a small learning-friendly application: `main.py` is the entry point, `alchemia/` contains reusable application code, `assets/` contains artwork and the local hand model, `tests/` contains automated checks, and `experiments/` contains standalone prototypes.

## What the application does

1. Opens the default webcam and mirrors the camera image.
2. Detects up to one hand and returns its 21 MediaPipe landmarks.
3. Classifies the hand pose using landmark distances and finger positions.
4. Tracks the hand center and approximate hand-box size.
5. Shows a three-element particle orbit after a fist/reset gesture.
6. On an element gesture, animates the matching visual from the reset orbit into its active pose. On reset, the active visual returns to its orbit while the other elements fade back in.
7. Keeps the active visual attached to the hand. Selected size follows hand size and pulses gently.

The runtime window is an OpenCV window titled **Hand Tracking**. Press **Q** to quit.

## Gesture controls

| Hand pose | Internal gesture | Result |
| --- | --- | --- |
| Fist | `FIST` | Reset to three animated particle atoms |
| Index finger pointing | `POINT` | Select AIR |
| Peace sign | `PEACE` | Select WATER |
| Open palm | `open_palm` | Select FIRE |
| Other pose | `UNKNOWN` | Keep the current selection unchanged |

Only one element is active at a time. A fist clears the active element. Gesture checks are rule-based, so camera angle, hand orientation, lighting, and how clearly fingers are separated can affect recognition.

## Element visuals

- **Reset/orbit:** Fire, water, and air are animated particle atoms with colored nuclei, rotating elliptical tracks, orbiting dots, and brightness/size variation. The three atoms move around the detected hand center.
- **Selected elements:** Each selected element is rendered as particles sampled from the visible pixels of its PNG. The source PNG is not drawn over the particle effect. The particles gently drift and twinkle while maintaining the image silhouette.
- **Water color:** Its sampled particle image uses a white-to-icy-blue-to-deeper-blue palette.
- **Sizing:** The selected visual scales with the hand-box side and has a smooth breathing pulse. Reset atom size is kept at a separate, smaller display scale.
- **Transitions:** `ElementTransition` uses smoothstep easing to interpolate the center and size. Opacity compositing fades particle atoms in and out during reset/selection transitions.

## Project layout

```text
ALCHEMIA/
├── alchemia/
│   ├── app.py                     # Main camera, gesture, and render loop
│   ├── gestures/
│   │   ├── gesture_classifier.py  # Landmark-based pose checks
│   │   ├── gesture_toggle.py      # Active-element selection/reset rules
│   │   └── hand_tracker.py        # Webcam and MediaPipe lifecycle
│   └── visuals/
│       ├── air.py                 # Transparent Air image renderer
│       ├── fire.py                # Transparent Fire image and flicker helpers
│       ├── water.py               # Transparent Water image renderer
│       ├── particle_atom.py       # Particle atoms and particle-image rendering
│       └── transition.py          # Smooth pose interpolation and orbit math
├── assets/
│   ├── images/                    # air.png, fire.png, water.png, experiments
│   └── models/                    # Local hand_landmarker.task model goes here
├── docs/                          # Project notes and references
├── experiments/                   # Standalone OpenCV/Pygame prototypes
├── tests/                         # Pytest unit/integration checks
├── main.py                        # Minimal command-line entry point
├── requirements.txt               # Python dependencies
└── README.md
```

### Main module responsibilities

- **`main.py`** imports and runs `alchemia.app.run()`; it intentionally contains very little application logic.
- **`alchemia/app.py`** creates the renderers and tracker, maps gestures to state changes, computes hand-relative positions/sizes, renders transitions and visuals, handles Q, and cleans up resources.
- **`alchemia/gestures/hand_tracker.py`** opens camera index `0`, mirrors frames, converts BGR to RGB for MediaPipe, detects hands in video mode, and releases camera/model resources.
- **`alchemia/gestures/gesture_classifier.py`** implements `distance`, `fist`, `point`, `open_palm`, and `peace` checks using MediaPipe's 21 landmarks.
- **`alchemia/gestures/gesture_toggle.py`** maps gesture strings to `FIRE`, `WATER`, `AIR`, or `None` and keeps an active element selected until reset.
- **`alchemia/visuals/particle_atom.py`** contains `ParticleAtom` for reset-orbit atoms and `ParticleImage` for image-shaped particles. Particle image points are sampled from non-transparent image pixels.
- **`alchemia/visuals/transition.py`** contains `ElementTransition` and the helper used to calculate an element's orbit pose.
- **`alchemia/visuals/{air,fire,water}.py`** load transparent BGRA assets, resize them, and alpha-composite them onto frames. They remain reusable even though the current active element visuals use particle-image rendering.
- **`experiments/`** holds learning prototypes. These scripts are independent and are not launched by `main.py`.

## Requirements

- Python 3.12 (the project has been developed with Python 3.12.10).
- A working webcam.
- A MediaPipe Hand Landmarker model file at `assets/models/hand_landmarker.task`.
- Packages listed in `requirements.txt` (notably MediaPipe, OpenCV, NumPy, and Pygame for experiments).

> The hand model is a local asset and may be excluded from version control. If it is missing, obtain a compatible MediaPipe Hand Landmarker task model and place it at the exact path above. The tracker currently expects that path and does not download the model automatically.

## Install and run

From the repository root, create and activate a virtual environment. PowerShell example:

```powershell
py -3.12 -m venv venv312
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\venv312\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Then start the application:

```powershell
python main.py
```

The app loads `assets/images/fire.png`, `water.png`, and `air.png` relative to the current working directory, so run it from the project root. Use **Q** while the camera window is focused to exit.

## Tests

Tests use pytest. Install it into the active virtual environment if it is not already available:

```powershell
python -m pip install pytest
```

Run the complete suite:

```powershell
python -m pytest -q
```

Run a focused file or set of files:

```powershell
python -m pytest tests/test_app_core.py tests/test_transition.py -q
```

Tests cover gesture routing and element toggling, conversion of normalized landmarks into frame coordinates, transition interpolation and orbit placement, image asset loading, opacity/clipping behavior, particle rendering, and webcam read failure handling. Most tests do not require a physical webcam; `test_hand_tracker.py` uses a fake camera.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| MediaPipe cannot load its model | Confirm `assets/models/hand_landmarker.task` exists and is a compatible task model. |
| Camera window is black or does not open | Close other apps using the camera; confirm the default webcam is available as camera index 0. |
| `cv2.imread` reports a missing element image | Run `python main.py` from the repository root and confirm the three PNG files exist in `assets/images/`. |
| Gestures are not recognized reliably | Use even lighting, keep the full hand in view, and make one gesture clearly at a time. |
| PowerShell blocks venv activation | Run the process-scoped `Set-ExecutionPolicy` command in the install steps, or invoke `venv312\Scripts\python.exe` directly. |
| App exits when camera read fails | `HandTracker.get_frame()` returns `(None, None)` on failed reads; the application then exits and releases resources. |

## Development notes

- OpenCV frames use **BGR** channel order. MediaPipe receives an RGB copy; the original BGR frame is kept for display/compositing.
- MediaPipe landmark `x` and `y` values are normalized (roughly 0 to 1). The app multiplies them by frame width/height to get pixel positions.
- The selected image's approximate side is based on `hand_size * 0.30 * SELECTED_ELEMENT_SCALE`; the pulse is then applied on top of that dimension.
- `ParticleImage` samples a bounded number of visible pixels from a 100x100 downsample. This keeps the point count manageable while approximating each PNG silhouette.
- `ParticleAtom` uses seeded random values so each run has a repeatable particle layout, with time-based motion providing animation.
- `requirements.txt` includes Pygame because standalone experiments use it; the main camera window is rendered with OpenCV.

## Current scope and future work

The integrated application currently supports one tracked hand, three gesture-selected elements, reset/selection transitions, particle-image active visuals, hand-relative selected sizing, and OpenCV camera display. The `experiments/` folder contains prototypes that are not part of the runtime flow.

Possible next improvements include stronger gesture smoothing/debouncing, configurable camera selection, delta-time-based animation, performance controls for particle count, and dedicated visual tuning for each element.
