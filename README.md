# 🔥 ALCHEMIA

### Gesture-Controlled Interactive Elemental Visual Experience

> Where gestures become elements, and elements become experiences.

---

## 📌 About the Project

**ALCHEMIA** is an interactive visual project that combines Computer Vision, Hand Gesture Recognition, Image Processing, and Real-Time Graphics to create an immersive experience.

The project aims to allow users to interact with digital elements through natural hand movements and gestures, without relying on conventional input devices such as keyboards or mice.

The initial development focuses on creating a dynamic **FIRE visual system** using Pygame and particle-based animation.

Rather than displaying static images, ALCHEMIA aims to transform visual elements into interactive experiences where particles can assemble, move, respond to hand movements, and dissolve into their surroundings.

The project is being developed incrementally, with an emphasis on understanding the underlying concepts, experimenting with different techniques, and building reusable components.

---

## 💭 Why I Am Building ALCHEMIA

ALCHEMIA started with a simple curiosity:

**What if we could interact with digital elements using nothing but our hands?**

I wanted to build something beyond conventional user interfaces, where physical movements could directly influence what happens on a screen.

The idea was to create an experience where hand gestures could summon, control, and transform visual elements, almost as if interacting with the elements themselves.

I chose this project because I wanted to challenge myself to explore multiple areas of programming and technology and understand how they could work together to create something meaningful.

ALCHEMIA provides an opportunity to explore the intersection of:

- Computer Vision
- Hand Gesture Recognition
- Image Processing
- Real-Time Graphics
- Particle Systems
- Interactive Application Development

More importantly, I don't want to build this project by simply copying existing implementations. I want to understand the concepts behind each component, experiment with them, encounter challenges, debug problems, and gradually develop the ability to build such systems independently.

**ALCHEMIA is not just about creating an interactive visual experience. It is also about learning how to turn an ambitious idea into a working software project.**

---

## 🔮 Project Vision

The long-term vision for ALCHEMIA is to create an immersive, gesture-controlled elemental visual experience.

The broader concept revolves around three elemental systems:

### 🔥 FIRE

Dynamic flames, glowing particles, energetic movements, and particle-based transformations.

### 💧 WATER

Fluid motion, flowing particles, wave-like movements, and smooth transitions.

### 🌪️ AIR

Atmospheric particles, swirling movements, flowing effects, and abstract visual patterns.

Each element will have its own visual identity, animation behaviour, and interaction mechanism.

The ultimate goal is to bring these elements together into a unified experience where users can summon, control, and transform visual elements through natural hand gestures.

---

## 🎯 Core Objectives

- Implement real-time hand tracking using MediaPipe.
- Develop a hand gesture recognition system.
- Integrate computer vision with Pygame.
- Create particle-based visual effects.
- Automatically extract particle target positions from images.
- Make visual elements respond to hand movements.
- Develop smooth particle transitions and animations.
- Create a modular and maintainable project architecture.

---

## ✨ Planned User Experience

The intended interaction flow is:

1. The webcam detects and tracks the user's hand.
2. The system identifies predefined hand gestures.
3. A specific gesture activates the corresponding elemental visual.
4. The visual appears near the user's hand.
5. The visual follows the user's hand movements.
6. Particles form, transform, and dissolve to create dynamic effects.
7. Different gestures control the visibility and behaviour of the visual elements.

---

## 🛠️ Technologies Used

| Technology   | Purpose                                     |
| ------------ | ------------------------------------------- |
| Python 3.12  | Primary programming language                |
| OpenCV       | Webcam access and computer vision           |
| MediaPipe    | Real-time hand landmark detection           |
| Pygame       | Rendering and interactive visual effects    |
| NumPy        | Numerical operations and image processing   |
| Math         | Distance calculations and particle movement |
| Git & GitHub | Version control and project management      |

### Development Environment

- Python: 3.12.10
- Pygame: 2.6.1
- Operating System: Windows
- Virtual Environment: `venv312`

---

## 🏗️ Project Architecture

The project follows a modular structure to keep different responsibilities separate.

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

Contains images and machine learning models required by the project.

**`alchemia/`**

Contains the main application modules.

- `gestures/`: Hand tracking and gesture classification.
- `visuals/`: Fire effects, particle systems, and image processing.

**`experiments/`**

Contains smaller experiments and practice programs developed while learning and testing individual concepts.

**`tests/`**

Contains tests for individual project components.

**`docs/`**

Stores additional project documentation and references.

---

## ✋ Hand Tracking and Gesture Recognition

ALCHEMIA uses MediaPipe Hand Landmarker to detect and track hand landmarks through a webcam.

The system identifies 21 landmarks on a detected hand.

These landmarks are used by the gesture classifier to identify predefined hand gestures.

### Current Gesture Mapping

| Gesture   | Assigned Action | Status      |
| --------- | --------------- | ----------- |
| Fist      | RESET           | Implemented |
| Point     | AIR             | Implemented |
| Peace     | WATER           | Implemented |
| open_palm | FIRE            | Implemented |

The gesture classification logic is maintained separately in:

`alchemia/gestures/gesture_classifier.py`

The hand tracking and webcam management logic is maintained in:

`alchemia/gestures/hand_tracker.py`

This separation allows the gesture recognition system to be maintained and integrated independently of the visual engine.

---

## 🔥 FIRE Visual Engine

FIRE is the primary focus of the initial development phase.

The objective is to create a dynamic, particle-based fire effect that can interact with the user's hand movements.

Instead of relying on a static image, the visual engine will use image processing and particle animation to create a more natural and interactive effect.

### Planned Development

#### 1. Fire Image Processing

- Load a Fire reference image.
- Resize the image appropriately.
- Inspect and analyse individual pixels.
- Separate the flame from its background.
- Extract visible pixel coordinates.

#### 2. Particle Generation

- Generate particles automatically from extracted image coordinates.
- Assign target positions to particles.
- Calculate movement towards target positions.
- Control particle size and colour.

#### 3. Particle Animation

- Implement upward particle movement.
- Add flickering and glowing effects.
- Introduce random movement and swirling.
- Implement particle fading and dissolution.
- Create natural-looking fire behaviour.

#### 4. Hand Interaction

- Display the webcam feed within the Pygame window.
- Calculate the hand's position using MediaPipe landmarks.
- Position the Fire visual near the hand.
- Make the Fire visual follow hand movements.
- Connect the visual engine to the existing gesture classifier.

#### 5. Visual Polish

- Add glowing trails.
- Improve particle transitions.
- Implement variations in fire intensity.
- Create more immersive visual effects.

---

## 🎓 Learning Outcomes

ALCHEMIA is also a hands-on learning project intended to strengthen my understanding of programming, computer vision, graphics, and software engineering.

### 1. Python Programming

- Writing modular and maintainable Python code.
- Understanding functions, classes, objects, and OOP principles.
- Working with modules and packages.
- Managing dependencies and virtual environments.
- Debugging and handling errors.

### 2. Computer Vision

- Understanding how computers process visual information.
- Working with webcam input using OpenCV.
- Understanding image formats and colour spaces.
- Processing image data and pixel information.
- Understanding real-time computer vision pipelines.

### 3. Hand Tracking and Gesture Recognition

- Understanding MediaPipe Hand Landmarker.
- Learning about hand landmarks and their coordinates.
- Calculating distances between landmarks.
- Developing rule-based gesture classification.
- Understanding challenges in real-time gesture detection.

### 4. Image Processing

- Understanding image dimensions, resolution, and scaling.
- Accessing and analysing individual pixels.
- Extracting foreground elements from images.
- Converting image information into coordinate data.
- Understanding coordinate transformations.

### 5. Computer Graphics and Pygame

- Understanding surfaces and rendering.
- Working with images and transformations.
- Understanding screen coordinates.
- Creating animations using game loops.
- Understanding frame rates and delta time.
- Developing interactive graphical applications.

### 6. Particle Systems and Animation

- Understanding particle positions, velocities, and acceleration.
- Implementing target-based particle movement.
- Creating particle spawning and destruction.
- Implementing fading, flickering, and glowing effects.
- Exploring randomness and procedural visual generation.

### 7. Software Engineering

- Designing modular project architectures.
- Separating responsibilities between components.
- Managing project assets and dependencies.
- Writing and running tests.
- Using Git and GitHub for version control.
- Documenting development decisions and progress.

### Overall Learning Goal

By completing ALCHEMIA, I aim to become more confident in translating ideas into functional applications, understanding unfamiliar technologies, connecting different systems, and solving problems independently.

---

## 🧩 Technical Challenges to Explore

During development, I aim to explore and overcome the following challenges:

- **Real-time processing:** Combining webcam input, hand tracking, gesture recognition, and graphics without introducing noticeable lag.
- **Gesture reliability:** Making gesture recognition work consistently across different hand positions and movements.
- **Coordinate mapping:** Converting hand landmark coordinates into positions within the Pygame display.
- **Image-to-particle conversion:** Automatically extracting useful pixel coordinates from an image and using them as particle target positions.
- **Natural animation:** Making particles move in ways that resemble natural elements rather than mechanical objects.
- **Visual integration:** Combining computer vision and graphical rendering into one coherent application.
- **Performance optimisation:** Handling large numbers of particles while maintaining smooth animation.

These challenges are an important part of the learning experience, not merely obstacles to completing the project.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Git
- Webcam
- Windows or another supported Python environment

### 1. Clone the Repository

```bash
git clone <repository-url>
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

From the project root:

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

The current test verifies that the gesture classifier functions can be imported successfully.

Additional tests will be introduced as more components are developed.

---

## 📍 Current Development Status

**Project Status: In Development**

| Component                      | Status      |
| ------------------------------ | ----------- |
| Project structure              | Completed   |
| Python environment setup       | Completed   |
| Dependency management          | Completed   |
| Gesture classification         | Implemented |
| MediaPipe hand tracking        | Implemented |
| HandTracker modularisation     | Implemented |
| Webcam resource cleanup        | Implemented |
| Pygame image loading           | Implemented |
| Fire image processing          | In Progress |
| Particle generation            | Planned     |
| Fire particle animation        | Planned     |
| Webcam integration with Pygame | Planned     |
| Hand-controlled Fire visual    | Planned     |
| Complete visual integration    | Planned     |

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

## 📖 Development Journey

ALCHEMIA is being developed incrementally, with each stage focusing on learning and implementing specific concepts.

The development journey includes:

1. Exploring Pygame fundamentals and graphical rendering.
2. Experimenting with OpenCV and webcam input.
3. Learning MediaPipe hand tracking and landmark detection.
4. Developing a rule-based hand gesture classifier.
5. Organising the project into modular components.
6. Experimenting with image loading, scaling, and pixel extraction.
7. Developing an image-based particle system.
8. Building interactive Fire visuals controlled by hand movements.

Each milestone represents both a technical achievement and a learning outcome.

This section will evolve as the project progresses, documenting important implementations, experiments, discoveries, and lessons learned.

---

## 💡 Development Philosophy

ALCHEMIA is being developed incrementally, with an emphasis on understanding rather than simply implementing.

The focus is on learning the underlying concepts, experimenting with visual techniques, and building reusable components.

Each system is developed and tested independently before being integrated into the main application.

The project prioritises:

- Modular architecture.
- Reusable components.
- Understandable and maintainable code.
- Real-time responsiveness.
- Creative experimentation.
- Continuous learning and improvement.

---

## 👩‍💻 Author

**Project:** ALCHEMIA

**Developer:** Gareema Kumari Gupta

**Primary Focus:** Computer Vision, Gesture Recognition, Interactive Graphics, and Particle Systems.

---

## ❤️ Final Note

ALCHEMIA is a journey of experimentation, learning, problem-solving, and creativity.

The goal is not simply to make something that works, but to understand how it works and develop the skills required to build something even more ambitious.

**ALCHEMIA — Where gestures become elements, and elements become experiences.** 🔥
