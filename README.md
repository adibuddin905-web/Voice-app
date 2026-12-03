---
title: Meri Awaaz Clone
emoji: 🎙️
colorFrom: indigo
colorTo: pink
sdk: gradio
sdk_version: 4.44.1
python_version: "3.10"
app_file: app.py
pinned: false
---

# 🎙️ Meri Awaaz Clone

Apni awaaz ka sample do, text likho, aur wahi text apni awaaz me (expressions ke saath) sun lo. Hindi + English.

## Bina kuch install kiye use karne ke 2 tareeke

### 1) Google Colab (sabse aasan, free GPU)
1. Is repo me `Voice_Clone.ipynb` kholo, ya Colab me File > Open notebook > GitHub tab me is repo ka link daalo.
2. Runtime > Change runtime type > **T4 GPU**.
3. Dono cells run karo. Last me ek `https://....gradio.live` link aayega, use kholo, wahi tumhara app hai.

### 2) Hugging Face Space (permanent link)
1. huggingface.co par free account banao > New Space > SDK: **Gradio**.
2. Is repo ki saari files (app.py, requirements.txt, README.md) Space me upload karo.
3. Kuch minute baad app ka permanent link mil jayega. (Free CPU par awaaz banne me 1-2 minute lag sakte hain.)
4. Optional auto-sync: GitHub repo > Settings > Secrets and variables > Actions: secret `HF_TOKEN` (HF write token), variables `HF_USERNAME` aur `HF_SPACE`. Uske baad GitHub par har update apne aap Space par chala jayega.

## Tips
- Sample 10-30 sec ka, shant jagah, bina music/echo.
- Khush/udaas/gussa ke alag sample do, model utna hi expression copy karta hai.
- Sirf apni awaaz clone karo. XTTS model ka license sirf non-commercial use ke liye hai.
