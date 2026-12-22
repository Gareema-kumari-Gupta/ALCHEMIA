# 🔥 ALCHEMIA
### Gesture-Controlled Interactive Visual Experience

> Transforming hand gestures into interactive visual experiences using computer vision, Python, and particle systems.

---

## 📌 About the Project

**ALCHEMIA** is an interactive visual project that aims to combine computer vision, hand gesture recognition, and real-time graphics to create an immersive experience.

The project focuses on allowing users to interact with digital elements through natural hand movements and gestures, without requiring traditional input devices such as a keyboard or mouse.

The initial development focuses on the **FIRE element**, with the goal of creating a visually rich, dynamic fire effect that responds to the user's hand movements.

Rather than displaying a simple static image, ALCHEMIA aims to generate visual effects using particles that can assemble, move, transform, and dissolve.

### ✨ Core Vision

The intended experience:

1. The webcam detects and tracks the user's hand.
2. The system recognises predefined hand gestures.
3. A specific gesture summons the Fire element.
4. The Fire visual appears and follows the user's hand movements.
5. Particles form the Fire visual using automatically extracted image coordinates.
6. The visual responds to gestures and movement.
7. The Fire effect can eventually dissolve into glowing particles and embers.

---

## 🎯 Project Objectives

- Implement real-time hand tracking using MediaPipe.
- Develop a hand gesture recognition system.
- Integrate computer vision with Pygame.
- Create a particle-based visual engine.
- Extract particle target positions automatically from images.
- Make visual elements respond to hand movements.
- Develop smooth transitions, glowing effects, and particle animations.
- Build a modular and maintainable project architecture.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Primary programming language |
| OpenCV | Webcam access, image processing and computer vision |
| MediaPipe | Real-time hand landmark detection |
| Pygame | Rendering and interactive visual effects |
| NumPy | Numerical operations and image processing |
| Math | Distance calculations and particle movement |

### Development Environment

- Python: 3.12.10
- Pygame: 2.6.1
- Virtual environment: `venv312`
- Operating System: Windows

---

## 🏗️ Project Structure

```text
ALCHEMIA/
│
├── assets/
│   ├── images/
│   │   ├── butterfly.png
│   │   └── fire.jpg
│   │
│   └── models/
│       └── hand_landmarker.task
│
├── alchemia/
│   ├── __init__.py
│   │
│   ├── gestures/
│   │   ├── __init__.py
│   │   ├── gesture_classifier.py
│   │   └── hand_tracker.py
│   │
│   └── visuals/
│       └── (visual modules to be developed)
│
├── experiments/
│   ├── opencv/
│   │   ├── demo.py
│   │   ├── practice.py
│   │   └── trial.py
│   │
│   └── pygame/
│       ├── basic.py
│       ├── image.py
│       ├── particle_test.py
│       ├── practice.py
│       └── fire_image.py
│
├── tests/
│   └── test_classifier.py
│
├── docs/
│   └── reference.txt
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Directory Responsibilities

**`assets/`**

Stores the images and machine learning models required by the project.

**`alchemia/`**

Contains the main application modules.

- `gestures/`: Hand tracking and gesture classification.
- `visuals/`: Fire effects, particle systems, and image processing.

**`experiments/`**

Contains smaller experiments and practice programs used during development.

**`tests/`**

Contains tests for individual project components.

**`docs/`**

Stores additional project documentation and references.

---

## ✋ Hand Gesture Recognition

ALCHEMIA uses MediaPipe Hand Landmarker to detect hand landmarks through the webcam.

The hand tracking system identifies 21 landmarks on a detected hand.

These landmarks are used by the gesture classifier to identify predefined gestures.

### Current Gesture Mapping

| Gesture | Action | Status |
|---|---|---|
| Fist | RESET | Implemented |
| Point | AIR | Implemented |
| Peace | WATER | Implemented |
| Claw | FIRE | Implemented |

The current gesture classifier is maintained separately in:

`alchemia/gestures/gesture_classifier.py`

The webcam and MediaPipe tracking logic is maintained in:

`alchemia/gestures/hand_tracker.py`

This separation makes the gesture recognition system easier to maintain and integrate with the visual engine.

---

## 🔥 Fire Visual Engine

The Fire element is the primary focus of the initial visual development phase.

The objective is to create a dynamic particle-based fire effect rather than relying on a static image.

### Planned Development

**1. Fire Image Processing**

- Load a Fire reference image.
- Resize the image appropriately.
- Inspect individual pixels.
- Separate the flame from its background.
- Extract visible pixel coordinates.

**2. Particle Generation**

- Generate particles automatically from extracted image coordinates.
- Assign target positions to particles.
- Calculate particle movement towards their targets.

**3. Particle Animation**

- Implement upward particle movement.
- Add flickering and glowing effects.
- Introduce random movement and swirling.
- Add particle fading and dissolution.

**4. Hand Interaction**

- Position the Fire visual around the user's hand.
- Make the visual follow hand movements.
- Connect the Fire visual to the existing gesture recognition system.

**5. Visual Polish**

- Add glowing trails.
- Improve particle transitions.
- Implement fire intensity variations.
- Create a more immersive visual experience.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Webcam
- Windows or another supported Python environment

### 1. Clone the Repository

```bash
git clone https://github.com/Gareema-kumari-Gupta/ALCHEMIA.git
```

Navigate into the project directory:

```bash
cd ALCHEMIA
```

### 2. Create a Virtual Environment

```bash
python -m venv venv312
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv312\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the Application

Run the following command from the project root:

```bash
python main.py
```

Press `q` to exit the current webcam tracking application.

---

## 🧪 Running Tests

To test the gesture classifier module:

```bash
python -m tests.test_classifier
```

The test currently verifies that the gesture classifier functions can be imported successfully.

---

## 📍 Current Development Status

**Project Status: In Development**

| Component | Status |
|---|---|
| Project structure | Completed |
| Python environment setup | Completed |
| Dependency management | Completed |
| Gesture classification | Implemented |
| MediaPipe hand tracking | Implemented |
| HandTracker modularisation | Implemented |
| Webcam resource cleanup | Implemented |
| Pygame image loading | In progress |
| Fire image processing | Planned |
| Particle generation | Planned |
| Fire particle animation | Planned |
| Hand-controlled Fire visual | Planned |
| Complete visual integration | Planned |

---

## 🗺️ Future Roadmap

### Phase 1 — FIRE
- Develop the Fire particle engine.
- Implement image-based particle formation.
- Integrate hand-controlled movement.
- Add advanced visual effects.

### Phase 2 — WATER
- Develop a water visual system.
- Implement fluid-like movement and transitions.
- Integrate gesture-based interaction.

### Phase 3 — AIR
- Develop an atmospheric particle system.
- Implement flowing and swirling visual effects.
- Integrate gesture-based interaction.

### Phase 4 — Integration
- Integrate all elemental visual systems.
- Improve transitions between elements.
- Develop a unified interactive experience.
- Optimise performance and responsiveness.

---

## 💡 Development Philosophy

ALCHEMIA is being developed incrementally.

The focus is on understanding the underlying concepts, experimenting with visual techniques, and building reusable components rather than relying entirely on prebuilt effects.

Each system is developed and tested independently before being integrated into the main application.

The project prioritises:

- Modular architecture.
- Reusable components.
- Understandable and maintainable code.
- Real-time responsiveness.
- Creative experimentation.

---

## 👩‍💻 Author

**Project:** ALCHEMIA

**Developer:** Gareema Kumari Gupta

**Primary Focus:** Computer Vision, Gesture Recognition, and Interactive Visual Development.

---

*ALCHEMIA — Where gestures become elements, and elements become experiences.* 🔥