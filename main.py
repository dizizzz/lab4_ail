from flask import Flask, request, send_file, render_template_string
from gtts import gTTS
import io

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="uk">
<head>
  <meta charset="utf-8">
  <title>Text → Speech (ЛР4)</title>
</head>
<body style="font-family: Arial; max-width: 700px; margin: 40px auto;">
  <h2>Лабораторна №4 — Генерування мовлення</h2>
  <form method="post" action="/tts">
    <label>Введіть текст:</label><br><br>
    <textarea name="text" rows="6" style="width:100%;" required>{{ default_text }}</textarea><br><br>
    <label>Мова:</label>
    <select name="lang">
      <option value="uk" selected>Українська</option>
      <option value="en">English</option>
      <option value="pl">Polski</option>
      <option value="de">Deutsch</option>
    </select>
    <button type="submit" style="margin-left: 10px;">Озвучити</button>
  </form>
  <p style="color:#555; margin-top:20px;">
    Після натискання завантажиться MP3 файл з озвучкою.
  </p>
</body>
</html>
"""

@app.get("/")
def index():
    return render_template_string(HTML, default_text="Привіт! Це тест озвучування тексту українською мовою.")

@app.post("/tts")
def tts():
    text = (request.form.get("text") or "").strip()
    lang = (request.form.get("lang") or "uk").strip()

    if not text:
        return "Помилка: порожній текст", 400

    mp3_bytes = io.BytesIO()
    tts = gTTS(text=text, lang=lang)
    tts.write_to_fp(mp3_bytes)
    mp3_bytes.seek(0)

    return send_file(
        mp3_bytes,
        mimetype="audio/mpeg",
        as_attachment=True,
        download_name="speech.mp3"
    )

if __name__ == "__main__":
    app.run(debug=True)