from pydub import AudioSegment

song = AudioSegment.from_mp3("Elaboração_2025_Lucilene_Lulu_audio.wav")
twenty_five_minutes = 10 * 60 * 2500
first_25_minutes = song[:twenty_five_minutes]
# O arquivo Aula_01_audio_10minutos.wav terá apenas os primeiros 10 minutos do áudio original.
first_25_minutes.export("Elaboração_2025_Lucilene_Lulu_audio.mp3", format="mp3")
