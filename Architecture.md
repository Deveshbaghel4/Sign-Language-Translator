This is **Level-1 only (Static Gesture Recognition)** and follows:

* Layered Architecture
* Separation of Concerns
* Scalable to Level-2
* Strict module boundaries
* No code (architecture only)

---

# 1. Folder Structure (Strict Modular Blueprint)

<pre class="overflow-visible! px-0!" data-start="398" data-end="1349"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>sign-</span><span>language</span><span>-translator/
│
├── docs/
│   ├── requirements.md
│   ├── architecture.md
│   └── data_flow.md
│
├── configs/
│   └── static_config.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── labels.json
│
├── models/
│   ├── checkpoints/
│   └── static_model.h5
│
├── logs/
│
├── src/
│   │
│   ├── </span><span>input</span><span>/
│   │   └── camera_service.py
│   │
│   ├── preprocessing/
│   │   ├── hand_detector.py
│   │   └── image_processor.py
│   │
│   ├── recognition/
│   │   ├── model_builder.py
│   │   ├── trainer.py
│   │   ├── evaluator.py
│   │   └── predictor.py
│   │
│   ├── pipeline/
│   │   └── translator_pipeline.py
│   │
│   ├── output/
│   │   ├── display_service.py
│   │   └── result_formatter.py
│   │
│   └── utils/
│       ├── config_loader.py
│       └── logger.py
│
├── app/
│   └── run_static_app.py
│
├── tests/
│   ├── test_preprocessing.py
│   ├── test_model.py
│   └── test_pipeline.py
│
├── requirements.txt
└── README.md
</span></span></code></div></div></pre>

---

# 2. File Responsibilities (Single Responsibility Principle)

## INPUT LAYER

### camera_service.py

**Responsibility**

* Initialize webcam
* Capture frames
* Provide frame stream to pipeline
* Handle camera errors

---

## PREPROCESSING LAYER

### hand_detector.py

**Responsibility**

* Detect hand region from frame
* Return bounding box or cropped image
* Abstract detection logic (MediaPipe or OpenCV)

### image_processor.py

**Responsibility**

* Resize image
* Normalize pixel values
* Convert to tensor
* Ensure model-compatible format

---

## RECOGNITION LAYER

### model_builder.py

**Responsibility**

* Define CNN architecture
* Load model weights
* Provide model instance

### trainer.py

**Responsibility**

* Load dataset
* Train model
* Save model
* Log training metrics

### evaluator.py

**Responsibility**

* Compute accuracy
* Generate confusion matrix
* Return evaluation metrics

### predictor.py

**Responsibility**

* Load trained model
* Perform inference
* Return predicted label + confidence

---

## PIPELINE LAYER

### translator_pipeline.py

**Responsibility**

* Orchestrate full flow:
  * Frame → Detection → Preprocessing → Prediction → Formatting
* Decouple UI from ML logic
* Act as system controller

---

## OUTPUT LAYER

### display_service.py

**Responsibility**

* Render text on video frame
* Display prediction

### result_formatter.py

**Responsibility**

* Map numeric class index → alphabet/word
* Format output string

---

## UTILS

### config_loader.py

**Responsibility**

* Load YAML configuration
* Provide config object globally

### logger.py

**Responsibility**

* Standardized logging
* Write logs to `/logs`

---

# 3. Function / Class Interface Contracts (Strict Interfaces)

Below are architectural contracts — not code.

---

## Camera Service Interface

<pre class="overflow-visible! px-0!" data-start="3149" data-end="3234"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class: CameraService
Methods:
    </span><span>start</span><span>()
    </span><span>read_frame</span><span>() → Frame
    </span><span>stop</span><span>()
</span></span></code></div></div></pre>

---

## Hand Detector Interface

<pre class="overflow-visible! px-0!" data-start="3269" data-end="3345"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class:</span><span></span><span>HandDetector</span><span>
</span><span>Methods:</span><span>
    </span><span>detect(frame:</span><span></span><span>Frame)</span><span></span><span>→</span><span></span><span>CroppedImage</span><span>
</span></span></code></div></div></pre>

---

## Image Processor Interface

<pre class="overflow-visible! px-0!" data-start="3382" data-end="3465"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class:</span><span></span><span>ImageProcessor</span><span>
</span><span>Methods:</span><span>
    </span><span>preprocess(image:</span><span></span><span>CroppedImage)</span><span></span><span>→</span><span></span><span>Tensor</span><span>
</span></span></code></div></div></pre>

---

## Model Builder Interface

<pre class="overflow-visible! px-0!" data-start="3500" data-end="3599"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class: ModelBuilder
Methods:
    </span><span>build_model</span><span>(config) → Model
    </span><span>load_weights</span><span>(path) → Model
</span></span></code></div></div></pre>

---

## Predictor Interface

<pre class="overflow-visible! px-0!" data-start="3630" data-end="3725"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class:</span><span></span><span>Predictor</span><span>
</span><span>Methods:</span><span>
    </span><span>predict(tensor:</span><span></span><span>Tensor)</span><span></span><span>→</span><span></span><span>(class_index,</span><span></span><span>confidence_score)</span><span>
</span></span></code></div></div></pre>

---

## Pipeline Interface

<pre class="overflow-visible! px-0!" data-start="3755" data-end="3845"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class: TranslatorPipeline</span><span>
</span><span>Methods:</span><span>
    process_frame(frame) → formatted_prediction
</span></span></code></div></div></pre>

Pipeline must NOT depend on UI implementation.

---

## Display Service Interface

<pre class="overflow-visible! px-0!" data-start="3930" data-end="4003"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Class: DisplayService</span><span>
</span><span>Methods:</span><span>
    render(frame, prediction_text)
</span></span></code></div></div></pre>

---

# 4. Data Flow Between Files (Strict Flow Definition)

This follows your defined inputs and outputs Idea

.

---

## Runtime Flow

<pre class="overflow-visible! px-0!" data-start="4172" data-end="4421"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>CameraService</span><span>.read_frame</span><span>()
        ↓
HandDetector</span><span>.detect</span><span>(frame)
        ↓
ImageProcessor</span><span>.preprocess</span><span>(cropped_image)
        ↓
Predictor</span><span>.predict</span><span>(tensor)
        ↓
ResultFormatter</span><span>.format</span><span>(class_index)
        ↓
DisplayService</span><span>.render</span><span>(frame, text)
</span></span></code></div></div></pre>

---

## Training Flow

<pre class="overflow-visible! px-0!" data-start="4446" data-end="4620"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Dataset</span><span></span><span>Loader</span><span>
        ↓
</span><span>ImageProcessor</span><span>
        ↓
</span><span>ModelBuilder</span><span>.</span><span>build_model</span><span>(</span><span>)</span><span>
        ↓
</span><span>Trainer</span><span>.</span><span>train</span><span>(</span><span>)</span><span>
        ↓
</span><span>Evaluator</span><span>.</span><span>evaluate</span><span>(</span><span>)</span><span>
        ↓
</span><span>Model</span><span></span><span>saved</span><span></span><span>in</span><span></span><span>/</span><span>models</span><span>
</span></span></code></div></div></pre>

---

## Configuration Flow

<pre class="overflow-visible! px-0!" data-start="4650" data-end="4719"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>config_loader.py
        ↓
Trainer / ModelBuilder / Predictor
</span></span></code></div></div></pre>

All hyperparameters must come from YAML — not hardcoded.

---

# 5. External Dependencies (Explicit Boundary Definition)

## Core ML

* TensorFlow or PyTorch
* NumPy

## Computer Vision

* OpenCV
* MediaPipe (optional for hand detection)

## Data Handling

* Pandas (optional for metrics)
* scikit-learn (confusion matrix)

## Visualization

* Matplotlib

## Configuration

* PyYAML

## Testing

* pytest

---

# Architectural Principles Enforced

1. Single Responsibility Principle
2. Dependency Inversion (pipeline does not depend on concrete model)
3. Separation of Concerns
4. Config-driven architecture
5. Extensibility (dynamic engine can later plug into recognition/)
6. Testability (every layer independently testable)

---

# Final System Nature

This is not just:

> "CNN + webcam"

This is:

> A layered, modular, extensible static gesture recognition platform designed according to formal software engineering principles and ready for Level-2 expansion.
