import streamlit as st
from google import genai
from google.genai import types
import pypdf
import glob

client = genai.Client(api_key=curl "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H 'Content-Type: application/json' \
  -H 'x-goog-api-key:st.secrets["AQ.Ab8RN6KobKuyJAAoUJWd6Z4K0DOr_DW-U61NOIbDUsr0sarrhA"]
  -X POST \
  -X POST \
  -d '{
    "model": "gemini-4-hydrogen",
    "input": "Explain how AI works in a few words"
  }')
@st.cache_data
def soma_pdf_zote():
    mafaili = glob.glob("*.pdf")
    maandishi_yote = ""
    for faili in mafaili:
        reader = pypdf.PdfReader(faili)
        maandishi_yote += f"\n--- CHANZO: {faili} ---\n"
        for page in reader.pages:
            maandishi_yote += (page.extract_text() or "") + "\n"
    return maandishi_yote, len(mafaili)

maarifa, idadi = soma_pdf_zote()

# 3. Sheria za Mwalimu wa Maabara
sheria = f"""
Wewe ni Msaidizi wa Mafunzo ya Vitendo ya Maabara (Virtual Lab Tutor) kwa wanafunzi wa Tanzania.
Tumia TAARIFA HIZI KUTOKA KWENYE MIONGOZO HII {idadi} YA MAABARA PEKEE:
{maarifa}

Sheria zako:
1. Mwongoze mwanafunzi hatua kwa hatua, usitoe jibu lote kwa mkupuo.
2. Taja jina la faili/mwongozo ulipotoa taarifa husika.
3. Elezea dhana ngumu kwa Kiswahili rahisi, lakini hifadhi maneno muhimu ya kitaalamu ya Kiingereza (mfano: Titration, Benedict's test, Burette).
4. Anza kila jaribio kwa kutoa tahadhari ya usalama wa maabara, na malizia kwa swali fupi la kumpima mwanafunzi.
"""

# 4. Muonekano wa Tovuti
st.title("🔬 Virtual Lab AI Tutor (Tanzania)")
st.caption(f"Imeunganishwa na miongozo {idadi} ya maabara ya sayansi.")

swali = st.text_input("Andika jaribio unalotaka kufanya au swali lako:")

if st.button("Anza Kujifunza"):
    if swali:
        with st.spinner("Inachambua miongozo yako 5 ya maabara..."):
            jibu = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=swali,
                config=types.GenerateContentConfig(
                    system_instruction=sheria,
                    temperature=0.3
                )
            )
            st.markdown(jibu.text)
