# 1️⃣ INPUT LAYER

## `camera_service.py`

### Class: `CameraService`

<pre class="overflow-visible! px-0!" data-start="416" data-end="585"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, camera_index: int, resolution: tuple)
</span><span>start</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>read_frame</span><span>(</span><span>self</span><span>) </span><span>-></span><span> Frame
</span><span>is_open</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>bool</span><span>
</span><span>stop</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>release</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

# 2️⃣ PREPROCESSING LAYER

## `hand_detector.py`

### Class: `HandDetector`

<pre class="overflow-visible! px-0!" data-start="669" data-end="802"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, config)
</span><span>detect</span><span>(</span><span>self</span><span>, frame: Frame) </span><span>-></span><span> CroppedImage | </span><span>None</span><span>
</span><span>get_bounding_box</span><span>(</span><span>self</span><span>, frame: Frame) </span><span>-></span><span> tuple | </span><span>None</span><span>
</span></span></code></div></div></pre>

---

## `image_processor.py`

### Class: `ImageProcessor`

<pre class="overflow-visible! px-0!" data-start="863" data-end="1063"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__</span><span>(self, config)
</span><span>resize</span><span>(self, image: CroppedImage) -> </span><span>Image</span><span>
</span><span>normalize</span><span>(self, image: Image) -> </span><span>Image</span><span>
</span><span>to_tensor</span><span>(self, image: Image) -> Tensor
</span><span>preprocess</span><span>(self, image: CroppedImage) -> Tensor
</span></span></code></div></div></pre>

---

# 3️⃣ RECOGNITION LAYER

## `model_builder.py`

### Class: `ModelBuilder`

<pre class="overflow-visible! px-0!" data-start="1145" data-end="1348"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, config)
</span><span>build_model</span><span>(</span><span>self</span><span>) </span><span>-></span><span> Model
</span><span>compile_model</span><span>(</span><span>self</span><span>, model: Model) </span><span>-></span><span> Model
</span><span>load_weights</span><span>(</span><span>self</span><span>, model: Model, path: </span><span>str</span><span>) </span><span>-></span><span> Model
</span><span>save_model</span><span>(</span><span>self</span><span>, model: Model, path: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

## `trainer.py`

### Class: `Trainer`

<pre class="overflow-visible! px-0!" data-start="1394" data-end="1634"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, model: Model, config)
</span><span>load_dataset</span><span>(</span><span>self</span><span>, dataset_path: </span><span>str</span><span>) </span><span>-></span><span> Dataset
</span><span>split_dataset</span><span>(</span><span>self</span><span>, dataset: Dataset) </span><span>-></span><span> tuple
</span><span>train</span><span>(</span><span>self</span><span>, train_data, val_data) </span><span>-></span><span> History
</span><span>save_checkpoint</span><span>(</span><span>self</span><span>, model: Model, path: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

## `evaluator.py`

### Class: `Evaluator`

<pre class="overflow-visible! px-0!" data-start="1684" data-end="1895"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__</span><span>(self, model: Model)
</span><span>evaluate</span><span>(self, test_data) -> dict
</span><span>compute_accuracy</span><span>(self, y_true, y_pred) -> </span><span>float</span><span>
</span><span>compute_confusion_matrix</span><span>(self, y_true, y_pred) -> Matrix
</span><span>plot_metrics</span><span>(self, history) -> </span><span>None</span><span>
</span></span></code></div></div></pre>

---

## `predictor.py`

### Class: `Predictor`

<pre class="overflow-visible! px-0!" data-start="1945" data-end="2120"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__</span><span>(self, model: Model, config)
</span><span>predict</span><span>(self, tensor: Tensor) -> tuple
</span><span>predict_batch</span><span>(self, tensors: list) -> list
</span><span>get_confidence</span><span>(self, prediction_vector) -> </span><span>float</span><span>
</span></span></code></div></div></pre>

Return type of `predict`:

<pre class="overflow-visible! px-0!" data-start="2148" data-end="2199"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>(class_index: </span><span>int</span><span>, confidence_score: </span><span>float</span><span>)
</span></span></code></div></div></pre>

---

# 4️⃣ PIPELINE LAYER

## `translator_pipeline.py`

### Class: `TranslatorPipeline`

<pre class="overflow-visible! px-0!" data-start="2290" data-end="2501"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(
    </span><span>self</span><span>,
    detector: HandDetector,
    processor: ImageProcessor,
    predictor: Predictor,
    formatter
)

</span><span>process_frame</span><span>(</span><span>self</span><span>, frame: Frame) </span><span>-></span><span></span><span>str</span><span>
</span><span>run</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>shutdown</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

# 5️⃣ OUTPUT LAYER

## `display_service.py`

### Class: `DisplayService`

<pre class="overflow-visible! px-0!" data-start="2582" data-end="2732"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, window_name: </span><span>str</span><span>)
</span><span>render</span><span>(</span><span>self</span><span>, frame: Frame, prediction_text: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>show</span><span>(</span><span>self</span><span>, frame: Frame) </span><span>-></span><span></span><span>None</span><span>
</span><span>close</span><span>(</span><span>self</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

## `result_formatter.py`

### Class: `ResultFormatter`

<pre class="overflow-visible! px-0!" data-start="2795" data-end="2975"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, label_map_path: </span><span>str</span><span>)
load_labels(</span><span>self</span><span>) -> </span><span>dict</span><span>
</span><span>format</span><span>(</span><span>self</span><span>, class_index: </span><span>int</span><span>) -> </span><span>str</span><span>
format_with_confidence(</span><span>self</span><span>, class_index: </span><span>int</span><span>, confidence: </span><span>float</span><span>) -> </span><span>str</span><span>
</span></span></code></div></div></pre>

---

# 6️⃣ UTILS LAYER

## `config_loader.py`

### Class: `ConfigLoader`

<pre class="overflow-visible! px-0!" data-start="3051" data-end="3130"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, config_path: </span><span>str</span><span>)
load(</span><span>self</span><span>) -> </span><span>dict</span><span>
get(</span><span>self</span><span>, key: </span><span>str</span><span>)
</span></span></code></div></div></pre>

---

## `logger.py`

### Class: `Logger`

<pre class="overflow-visible! px-0!" data-start="3174" data-end="3347"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>__init__(</span><span>self</span><span>, log_dir: </span><span>str</span><span>)
</span><span>info</span><span>(</span><span>self</span><span>, message: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>warning</span><span>(</span><span>self</span><span>, message: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>error</span><span>(</span><span>self</span><span>, message: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span><span>debug</span><span>(</span><span>self</span><span>, message: </span><span>str</span><span>) </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

# 7️⃣ APPLICATION ENTRY

## `run_static_app.py`

Top-level functions required:

<pre class="overflow-visible! px-0!" data-start="3434" data-end="3503"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>initialize_services</span><span>(config_path: </span><span>str</span><span>) </span><span>-></span><span> tuple
</span><span>main</span><span>() </span><span>-></span><span></span><span>None</span><span>
</span></span></code></div></div></pre>

---

# 8️⃣ TEST LAYER (Minimum Required)

## `test_preprocessing.py`

<pre class="overflow-visible! px-0!" data-start="3575" data-end="3631"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>test_hand_detection</span><span>()
</span><span>test_image_preprocessing</span><span>()
</span></span></code></div></div></pre>

## `test_model.py`

<pre class="overflow-visible! px-0!" data-start="3653" data-end="3709"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>test_model_build</span><span>()
</span><span>test_model_prediction_shape</span><span>()
</span></span></code></div></div></pre>

## `test_pipeline.py`

<pre class="overflow-visible! px-0!" data-start="3734" data-end="3771"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>test_pipeline_process_frame</span><span>()
</span></span></code></div></div></pre>

---

# 9️⃣ SYSTEM-WIDE TYPE CONTRACTS (Implicit but Required)

The following conceptual types must exist across the system:

<pre class="overflow-visible! px-0!" data-start="3898" data-end="3966"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>Frame</span><span>
</span><span>CroppedImage</span><span>
</span><span>Image</span><span>
</span><span>Tensor</span><span>
</span><span>Model</span><span>
</span><span>Dataset</span><span>
</span><span>History</span><span>
</span><span>Matrix</span><span>
</span></span></code></div></div></pre>

(These may be library-provided types but must be consistently used.)

---

# 🔒 Strict Interface Enforcement Summary

Total Required Classes:

* CameraService
* HandDetector
* ImageProcessor
* ModelBuilder
* Trainer
* Evaluator
* Predictor
* TranslatorPipeline
* DisplayService
* ResultFormatter
* ConfigLoader
* Logger

Total Required Entry Points:

* initialize_services()
* main()

Total Required Core Methods: 45+
