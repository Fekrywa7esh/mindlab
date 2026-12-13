import random
import time

import pandas as pd
import streamlit as st

COLORS = ["red", "blue", "green", "orange"]
ROUNDS = 20

# session_state keeps values between clicks
s = st.session_state
if "results" not in s:
    s.started, s.results, s.trial = False, [], None


def start():
    s.started, s.results, s.trial = True, [], None


def new_trial():
    word = random.choice(COLORS)
    if random.random() < 0.5:
        ink = word  # match
    else:
        ink = random.choice([c for c in COLORS if c != word])  # mismatch
    s.trial = (word, ink, time.time())


def answer(choice):
    word, ink, shown_at = s.trial
    s.results.append({
        "type": "match" if word == ink else "mismatch",
        "seconds": time.time() - shown_at,
        "correct": choice == ink,
    })
    s.trial = None


st.title("MindLab: Stroop Test")

if not s.started:
    st.write("A color word will appear. Click the color of the **ink**, "
             "not what the word says. Be quick and accurate.")
    st.caption("Your results stay in this session unless you download them.")
    st.button("Start", on_click=start)

elif len(s.results) < ROUNDS:
    if s.trial is None:
        new_trial()
    word, ink, _ = s.trial
    st.write(f"Round {len(s.results) + 1} of {ROUNDS}")
    st.markdown(f"<h1 style='color:{ink}; text-align:center'>{word.upper()}</h1>",
                unsafe_allow_html=True)
    for column, color in zip(st.columns(len(COLORS)), COLORS):
        column.button(color.title(), on_click=answer, args=(color,))

else:
    df = pd.DataFrame(s.results)
    st.subheader("Your results")
    st.write(f"Accuracy: {df['correct'].mean():.0%}")
    st.write("Average seconds per correct answer")
    st.bar_chart(df[df["correct"]].groupby("type")["seconds"].mean())
    st.download_button("Save results (CSV)", df.to_csv(index=False), "results.csv")
    st.button("Play again", on_click=start)
