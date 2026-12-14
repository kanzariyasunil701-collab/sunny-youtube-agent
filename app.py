import streamlit as st
from google import genai

st.set_page_config(
    page_title="SUNNY AI - YouTube JARVIS",
    page_icon="🤖",
    layout="wide"
)

# Gemini settings (free tier). Change the model names here if Google renames them.
GEMINI_MODEL = "gemini-3.8-flash"
FALLBACK_MODEL = "gemini-3.5-flash-lite"

LENGTH_GUIDE = {
    "Shorts": "about 55 words of narration, 5 short scenes (a 20-25 second video)",
    "5 મિનિટ": "about 600 words of narration (a 5 minute video)",
    "10 મિનિટ": "about 1200 words of narration (a 10 minute video)",
    "15-20 મિનિટ": "about 2000 words of narration (a 15-20 minute video)",
}


def generate_story(topic, duration):
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        raise RuntimeError("NO_KEY")

    client = genai.Client(api_key=api_key)
    prompt = (
        "You are a YouTube story writer. Write an engaging story in Gujarati "
        f"on this topic: {topic}\n"
        f"Length: {LENGTH_GUIDE.get(duration, '')}.\n"
        "Give a catchy title first, then the story. "
        "Write only the title and story, nothing else."
    )

    last_error = None
    for model in (GEMINI_MODEL, FALLBACK_MODEL):
        try:
            response = client.models.generate_content(model=model, contents=prompt)
            if response.text:
                return response.text
        except Exception as e:
            last_error = e
    raise last_error or RuntimeError("EMPTY")

st.title("🤖 SUNNY AI")
st.subheader("તમારો પોતાનો YouTube JARVIS")

st.success("તમારો AI Agent તૈયાર થઈ રહ્યો છે!")

st.sidebar.title("🎬 SUNNY AI MENU")

menu = st.sidebar.radio(
    "કામ પસંદ કરો",
    [
        "🏠 Home",
        "📖 Story Creator",
        "🎭 Character Creator",
        "🎬 Video Prompts",
        "📁 My Projects"
    ]
)

if menu == "🏠 Home":
    st.header("નમસ્તે! SUNNY AI માં આપનું સ્વાગત છે.")
    st.write("હું તમારો YouTube કામનો AI સહાયક બનીશ.")
    st.info("ગુજરાતીમાં તમારી કમાન્ડ આપો.")

    st.subheader("મારું કામ")
    st.write("📖 ગુજરાતી વાર્તા બનાવવી")
    st.write("🎭 પાત્રો તૈયાર કરવા")
    st.write("🎬 વીડિયો પ્રોમ્પ્ટ લખવા")
    st.write("📁 પ્રોજેક્ટ સાચવવા")

elif menu == "📖 Story Creator":
    st.header("📖 YouTube Story Creator")

    topic = st.text_input("વાર્તાનો વિષય લખો")
    duration = st.selectbox(
        "વિડિયોની લંબાઈ",
        ["Shorts", "5 મિનિટ", "10 મિનિટ", "15-20 મિનિટ"]
    )

    if st.button("વાર્તા માટે તૈયારી કરો"):
        if topic:
            with st.spinner("વાર્તા લખાઈ રહી છે..."):
                try:
                    st.session_state["story_text"] = generate_story(topic, duration)
                except Exception as e:
                    st.session_state.pop("story_text", None)
                    msg = str(e)
                    if msg == "NO_KEY":
                        st.error("GEMINI_API_KEY Streamlit Secrets માં મળી નથી.")
                    elif "429" in msg or "RESOURCE_EXHAUSTED" in msg:
                        st.warning("મફત મર્યાદા પૂરી થઈ. થોડી વાર પછી ફરી પ્રયત્ન કરો.")
                    else:
                        st.error("વાર્તા બનાવી શકાઈ નહીં. ફરી પ્રયત્ન કરો.")
                        st.caption(type(e).__name__)
        else:
            st.warning("પહેલાં વિષય લખો.")

    if "story_text" in st.session_state:
        st.subheader("તમારી વાર્તા")
        st.write(st.session_state["story_text"])

elif menu == "🎭 Character Creator":
    st.header("🎭 Character Creator")
    st.write("વાર્તાનાં પાત્રો તૈયાર કરવા માટેનું વિભાગ.")

elif menu == "🎬 Video Prompts":
    st.header("🎬 Video Prompt Creator")
    st.write("Google Flow માટે Scene Prompts તૈયાર કરવાનું વિભાગ.")

elif menu == "📁 My Projects":
    st.header("📁 My Projects")
    st.write("તમારા YouTube પ્રોજેક્ટનું મેનેજમેન્ટ અહીં થશે.")

st.divider()
st.caption("SUNNY AI | Your Personal YouTube Assistant")