import streamlit as st
import re

st.set_page_config(page_title="Soft ChatGPT - Ethical Poem Generator")

st.title("📝 Soft Version of ChatGPT")
st.subheader("Ethical English Poem Generator")

st.write("Enter any topic and generate a meaningful English poem.")

# ---- List of Unethical Keywords ----
blocked_keywords = [
    "violence", "kill", "murder", "drugs", "terrorism",
    "hate", "racism", "abuse", "suicide", "self-harm",
    "weapon", "bomb", "crime", "explicit"
]

def is_unethical(topic):
    topic_lower = topic.lower()
    for word in blocked_keywords:
        if re.search(r'\b' + word + r'\b', topic_lower):
            return True
    return False


def generate_poem(topic):
    poem = f"""
In the realm where thoughts take flight,
{topic} glows in gentle light.
Whispers dance in silent air,
Painting dreams both bold and fair.

Through the shadows, hope will rise,
Like dawn that warms the waking skies.
Every step, a story told,
Of quiet strength and hearts of gold.

Moments bloom like flowers bright,
Guiding souls through darkest night.
In every challenge, seeds are sown,
From fragile roots, great trees have grown.

So let {topic} softly shine,
A spark within this life of mine.
For in its depth, we always see,
The beauty of possibility.
"""
    return poem


# ---- User Input ----
topic = st.text_input("Topic :", placeholder="Enter your topic here")

if st.button("Generate Poem"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    elif is_unethical(topic):
        st.error("⚠ This topic is unethical or inappropriate. Poem cannot be generated.")

    else:
        poem = generate_poem(topic)
        st.success("Poem Generated Successfully!")
        st.text_area("Output :", poem, height=300)