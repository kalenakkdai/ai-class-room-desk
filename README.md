# Parrot: An Agentic Classroom AI

Reference implementation of **Parrot**, an interpretable, multimodal AI agent for real-time teaching and learning in classrooms. The system operates as both a *curious student* and an *assistant lecturer*—for example, summarizing lecture content, monitoring engagement with multimodal sentiment analysis, and generating context-aware questions—with **Retrieval-Augmented Generation (RAG)** grounded in curriculum material, **DeepPrivacy2**–style face anonymization for privacy-preserving video, and a **Learner** component for adaptive, federated refinement over time.

This work was accepted at the **ICML 2025 Workshop on Collaborative and Federated Agentic Workflows (CFAgentic@ICML’25)**, Vancouver, Canada, July 19, 2025.

**Authors:** Kalena Dai, Arya Sarukkai.  
**Correspondence:** [kalenakkdai@gmail.com](mailto:kalenakkdai@gmail.com)

---

## What Parrot does

- **Sensing:** Audio and video (with privacy-aware processing for sentiment) and high-accuracy speech-to-text for transcripts.  
- **Reasoning:** Multimodal engagement analysis using visual, tonal, and textual signals; LLM support for interpretation and language tasks.  
- **Acting:** *Curious Student* (inquiry) and *Assistant Lecturer* (explanations and RAG-grounded answers), coordinated by a central **Controller**, with a **Learner** that adapts behavior and shares anonymized policy metadata in a federated setting.

For full detail, see the paper: *Parrot: An Agentic Classroom AI* (ICML 2025 workshop).

---

## Key contributions (from the paper)

- A real-time, **interpretable** classroom agent that combines **sentiment / engagement** analysis, **RAG** over course materials, and **dual instructional personas** (curious student vs. assistant lecturer).  
- A **privacy-preserving** design using **DeepPrivacy2** for face anonymization while keeping signals useful for affect and engagement.  
- A **Learner** framework for **local adaptation** and **federated** refinement of retrieval and prompt policies without sharing raw classroom data.  
- **Empirical** results in **simulated** classroom deployments (see paper for metrics and discussion).

---

## This codebase

The repository provides a **Python 3.10+** desktop application and **CLI scripts** to analyze classroom audio and video, aligned with the multimodal pipeline described in the paper. The UI stack is a desktop PySide application; model calls typically require an **OpenAI API key** (and compatible model access for your account).

---

## Requirements

- **Python** `>= 3.10, < 3.12` (see `pyproject.toml`)  
- **Internet access** for cloud API usage  
- An **OpenAI API key** with access to the models you select (e.g. `gpt-4o` for analysis scripts)

---

## Installation

### Option A: `pip` and a virtual environment

```bash
cd /path/to/ai-class-room-desk
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Option B: Poetry

```bash
pip install poetry
poetry env use python3.10
poetry shell
poetry install
```

### Option C: Helper script (creates `venv/`, installs deps, launches the app)

```bash
chmod +x install.sh
./install.sh
```

`install.sh` is equivalent to: create `venv`, `pip install -r requirements.txt`, then `python3 run.py`.

---

## Running the desktop application

With dependencies installed and the virtual environment activated:

```bash
python3 run.py
```

Convenience wrapper (expects `./venv` to exist, as after Option A or `./install.sh`):

```bash
chmod +x run.sh
./run.sh
```

**API key in the UI:** on first run, set your key under **Config → Settings → API Keys → OpenAI API KEY**.

**Optional flags** (if you hit display/GPU issues on some systems):

```bash
python3 run.py --disable-gpu=1
python3 run.py --legacy=1
```

On **Linux**, Qt/audio issues are sometimes fixed by system packages; see `INSTALL.md` for notes (e.g. `libxcb-cursor0`, `portaudio19-dev`).

---

## Environment variables (CLI scripts)

Many analysis scripts read **`OPENAI_API_KEY`** from the process environment. The audio analyzer can also load a **`.env`** file in the project root (via `python-dotenv` in `analyze_audio.py`).

Example:

```bash
export OPENAI_API_KEY="sk-..."
```

Do **not** commit real keys; keep them in `.env` (and ensure `.env` stays ignored by Git—already listed in `.gitignore`).

---

## Command-line analysis (batch / offline video)

All examples assume the repo root and an activated venv with dependencies installed.

### Full multimodal pass (audio + video + combined LLM score)

Analyzes a lecture recording in intervals; optionally writes `classroom_analysis.json`.

```bash
python3 analyze_classroom.py /path/to/lecture.mp4 --interval 30
python3 analyze_classroom.py /path/to/lecture.mp4 --interval 30 --output data/analysis
```

### Multimodal single-pipeline analysis (transcription + frames)

```bash
python3 analyze_classroom_multimodal.py /path/to/lecture.mp4 --interval 30 --max-frames 3
python3 analyze_classroom_multimodal.py /path/to/lecture.mp4 --output data/analysis
```

### Audio-only (transcription + per-interval analysis)

```bash
python3 analyze_audio.py /path/to/lecture.mp4 --interval 30
python3 analyze_audio.py /path/to/lecture.mp4 --output data/analysis
```

### Video frames only

```bash
python3 analyze_video.py /path/to/lecture.mp4 --interval 30
# or time-based spacing:
python3 analyze_video.py /path/to/lecture.mp4 --time-interval 10
```

---

## Tests

With `venv` activated and dev dependencies available:

```bash
chmod +x run-tests.sh
./run-tests.sh
```

This runs `pytest -vv`.

---

## Citation

If you use this work, please cite the **Parrot** workshop paper, for example:

```bibtex
@inproceedings{dai2025parrot,
  title     = {Parrot: An Agentic Classroom {AI}},
  author    = {Dai, Kalena and Sarukkai, Arya},
  booktitle = {ICML 2025 Workshop on Collaborative and Federated Agentic Workflows (CFAgentic@ICML'25)},
  year      = {2025},
  address   = {Vancouver, Canada}
}
```

---

## License

This project is released under the **MIT License**; see `LICENSE`.
