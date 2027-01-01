import random
import time
from html import escape
from io import BytesIO
from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps
from ultralytics import YOLO

MODEL_PATH = Path(__file__).with_name("best.onnx")
st.set_page_config(page_title="BoneScan AI", page_icon="🦴", layout="wide")


def show(code):
    st.markdown(code, unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return YOLO(str(MODEL_PATH), task="detect")


show("""<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@600;900&family=Manrope:wght@400;700&display=swap');
.stApp{color:#EAF6FF;font-family:Manrope,sans-serif;background:radial-gradient(circle at 15% 20%,#8B5CF677,transparent 40%),radial-gradient(circle at 85% 25%,#38E1FF55,transparent 40%),radial-gradient(circle at 50% 100%,#FF4D8D55,transparent 50%),#050B1F;background-size:170% 170%;animation:aurora 12s ease-in-out infinite alternate}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:1000px}
.sky{position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:0}
.dot{position:absolute;bottom:-10px;border-radius:50%;background:#38E1FF;box-shadow:0 0 12px 2px #38E1FF;animation:rise linear infinite}
.bone{position:absolute;bottom:-60px;font-style:normal;opacity:.22;animation:fly linear infinite}
.grid{position:absolute;left:-50%;right:-50%;bottom:0;height:38vh;opacity:.45;background-image:linear-gradient(#8B5CF6 1px,transparent 1px),linear-gradient(90deg,#38E1FF 1px,transparent 1px);background-size:48px 48px;transform:perspective(350px) rotateX(62deg);transform-origin:bottom;animation:grid 1.6s linear infinite;-webkit-mask-image:linear-gradient(transparent,#000)}
.orb{position:relative;width:190px;height:190px;margin:0 auto}
.orb b{position:absolute;inset:0;border-radius:50%;border:3px solid transparent;border-top-color:#38E1FF;border-bottom-color:#FF4D8D;box-shadow:0 0 30px #38E1FF55;animation:spin 4s linear infinite}
.orb b:nth-child(2){inset:18px;border-top-color:#8B5CF6;animation-duration:2.6s;animation-direction:reverse}
.orb b:nth-child(3){inset:36px;border:2px dashed #38E1FF88;animation-duration:9s}
.orb span{position:absolute;inset:0;display:grid;place-items:center;font-size:64px;animation:beat 2s ease-in-out infinite}
.orb em{position:absolute;left:10px;right:10px;height:3px;background:#38E1FF;box-shadow:0 0 22px 7px #38E1FF88;animation:sweep 2.6s ease-in-out infinite alternate}
.title{font-family:Orbitron,sans-serif;font-weight:900;text-align:center;font-size:clamp(2.3rem,9vw,5rem);background:linear-gradient(90deg,#fff,#38E1FF,#8B5CF6,#FF4D8D,#fff);background-size:300%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 5s linear infinite}
.words{height:2rem;line-height:2rem;overflow:hidden;text-align:center;font-size:1.2rem}
.words div{animation:words 9s infinite}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;margin:26px 0}
.card{background:#0D1A3Bcc;border:1px solid #38E1FF55;border-radius:20px;padding:20px;text-align:center;backdrop-filter:blur(10px);animation:appear .8s both;transition:transform .3s,box-shadow .3s}
.card:hover{transform:translateY(-10px) scale(1.03);box-shadow:0 0 35px #8B5CF6}
.card strong{display:block;font-family:Orbitron,sans-serif;font-size:1.7rem;color:#38E1FF}
[data-testid="stFileUploader"] *,[data-testid="stSlider"] *,[data-testid="stWidgetLabel"] *{color:#EAF6FF}
[data-testid="stFileUploaderDropzone"]{background:#0B1634dd;border:2px solid #38E1FF;border-radius:20px;animation:glow 2s ease-in-out infinite alternate}
[data-testid="stFileUploaderDropzone"] button{background:#1B2E6B;border:1px solid #38E1FF}
[data-testid="stImage"] img{border-radius:18px;box-shadow:0 0 40px #38E1FF66;animation:appear .9s both}
.verdict{padding:20px;margin:22px 0;border-radius:20px;text-align:center;font-family:Orbitron,sans-serif;font-size:1.25rem;border:2px solid #38E1FF;background:#38E1FF22}
.hit{border-color:#FF4D8D;background:#FF4D8D2b;animation:alarm 1.2s ease-in-out infinite alternate}
.bar{height:14px;margin:6px 0 16px;border-radius:9px;background:#16265A;overflow:hidden}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#38E1FF,#8B5CF6,#FF4D8D);animation:grow 1.4s ease-out both}
.stDownloadButton button{width:100%;border:0;border-radius:40px;color:#fff;font-weight:700;background:linear-gradient(90deg,#8B5CF6,#FF4D8D);box-shadow:0 0 25px #FF4D8D88}
@keyframes aurora{from{background-position:0 0}to{background-position:100% 100%}}
@keyframes rise{to{transform:translateY(-110vh)}}
@keyframes fly{to{transform:translateY(-115vh) rotate(360deg)}}
@keyframes grid{to{background-position:0 48px,0 0}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes beat{50%{transform:scale(1.18)}}
@keyframes sweep{from{top:15px}to{top:172px}}
@keyframes shine{to{background-position:300%}}
@keyframes words{0%,27%{transform:translateY(0)}33%,60%{transform:translateY(-2rem)}66%,94%{transform:translateY(-4rem)}}
@keyframes appear{from{opacity:0;transform:translateY(30px) scale(.96)}}
@keyframes glow{from{box-shadow:0 0 8px #38E1FF}to{box-shadow:0 0 38px #FF4D8D}}
@keyframes alarm{to{box-shadow:0 0 45px #FF4D8D}}
@keyframes grow{from{width:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>""")

rnd = random.Random(7)
dots = "".join(
    f'<i class="dot" style="left:{rnd.randint(0, 100)}%;width:{(s := rnd.randint(2, 6))}px;height:{s}px;'
    f'animation-duration:{rnd.randint(7, 18)}s;animation-delay:-{rnd.randint(0, 18)}s"></i>'
    for _ in range(45)
)
bones = "".join(
    f'<i class="bone" style="left:{i * 10 + rnd.randint(0, 6)}%;font-size:{rnd.randint(20, 48)}px;'
    f'animation-duration:{rnd.randint(16, 30)}s;animation-delay:-{rnd.randint(0, 30)}s">🦴</i>'
    for i in range(10)
)
show(f'<div class="sky">{dots}{bones}<div class="grid"></div></div>')
show('<div class="orb"><b></b><b></b><b></b><span>🦴</span><em></em></div>'
     '<div class="title">BoneScan AI</div>'
     '<div class="words"><div>See the fracture in seconds<br>AI-powered X-ray scanning<br>Built with YOLO26</div></div>')
show('<div class="cards">'
     '<div class="card"><strong>01</strong>Upload an X-ray</div>'
     '<div class="card" style="animation-delay:.2s"><strong>02</strong>AI scans the bones</div>'
     '<div class="card" style="animation-delay:.4s"><strong>03</strong>See the highlighted areas</div></div>')

if not MODEL_PATH.exists():
    st.error("best.onnx not found. Put it in the same folder as app.py.")
    st.stop()

file = st.file_uploader("Drop your X-ray here", type=["jpg", "jpeg", "png", "jfif", "webp"])
conf = st.slider("Minimum confidence", 0.05, 0.95, 0.25, 0.05)

if file:
    image = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    with st.spinner("Scanning the bones..."):
        model = load_model()
        start = time.perf_counter()
        result = model.predict(image, conf=conf, imgsz=640, verbose=False)[0]
        seconds = time.perf_counter() - start
    annotated = Image.fromarray(result.plot()[..., ::-1])
    found = [(result.names[int(c)], s) for c, s in
             zip(result.boxes.cls.tolist(), result.boxes.conf.tolist())]

    left, right = st.columns(2)
    left.image(image, caption="Original", width="stretch")
    right.image(annotated, caption="AI result", width="stretch")

    if found:
        show(f'<div class="verdict hit">⚠ {len(found)} area(s) detected</div>')
    else:
        show('<div class="verdict">No detections. This does not rule out a fracture.</div>')

    top = max((s for _, s in found), default=0)
    show(f'<div class="cards"><div class="card"><strong>{len(found)}</strong>Detections</div>'
         f'<div class="card"><strong>{top:.0%}</strong>Top confidence</div>'
         f'<div class="card"><strong>{seconds:.2f}s</strong>Scan time</div></div>')

    for name, score in found:
        show(f'{escape(name)}: <b>{score:.0%}</b><div class="bar"><i style="width:{score * 100:.0f}%"></i></div>')

    buffer = BytesIO()
    annotated.save(buffer, format="PNG")
    st.download_button("Download result", buffer.getvalue(), "result.png", "image/png")

st.caption("Educational project, not a medical diagnosis. Always consult a doctor.")
