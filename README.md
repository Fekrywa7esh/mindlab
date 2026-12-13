# MindLab: Stroop Test

A small web app based on the Stroop effect: people are usually slower to name the ink color
of a word when the word spells a different color.

## What it does
- Runs 20 rounds with matching and mismatched words
- Records reaction time and accuracy
- Charts the average time for each type and lets you download the results

## Run it
    pip install -r requirements.txt
    streamlit run app.py

Built with Python, Streamlit and pandas. Reaction times include a small app delay,
so this is for learning, not research-grade measurement.
