
# SwimSense

Adaptive swim-session planner for recreational swimmers.

SwimSense generates a weekly swim plan from a swimmer's level, goals and available
time, then nudges the total volume up or down based on how hard last week felt.
It focuses on being simple, readable and realistic rather than over-engineered.

## Features

- Choose your level (Beginner / Intermediate / Advanced)
- Pick a primary goal: Endurance, Speed, or General fitness
- Set how many sessions per week and approximate session duration
- Mark whether last week felt too easy / about right / too hard
- Get a structured weekly plan with warm-up, main set and cool-down for each session

## Tech stack

- **Python** for the core planning logic
- **Streamlit** for a lightweight web interface

The planning logic lives in `swimsense/planner.py` and is kept intentionally
transparent and rule-based so it is easy to extend or critique.

## Getting started

1. Clone the repository:

   ```bash
   git clone https://github.com/<your-username>/swimsense.git
   cd swimsense
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL that Streamlit prints (usually http://localhost:8501)
   in your browser.

## Tests

There is a small test in `tests/test_planner.py`. To run it:

```bash
pip install pytest
pytest
```

## Roadmap ideas

- Store past weeks and compute genuine progression rather than one-step adjustment
- Add simple pace guidance (e.g. send-offs or target 100m times)
- Allow exporting sessions as a PDF or printable view
- Add support for open-water focused sessions
