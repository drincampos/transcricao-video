'''

def separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida):
    # Extrair apenas o vídeo (sem áudio)
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-an', '-vcodec', 'copy', '-y', arquivo_video_saida])
    
    # Extrair apenas o áudio em formato AAC (M4A)
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-vn', '-acodec', 'aac', '-b:a', '192k', '-y', arquivo_audio_saida])

if __name__ == '__main__':
    arquivo_entrada = 'Aula_01.mp4'
    arquivo_video_saida = 'Aula_01_sem_audio.mp4'
    arquivo_audio_saida = 'Aula_01_audio.m4a'  # Mudança na extensão para M4A
    separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida)

'''


# VERSAO 2 DO CLOUD

import subprocess

def separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida):
    # Extrair apenas o vídeo (sem áudio)
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-an', '-vcodec', 'copy', '-y', arquivo_video_saida])
    
    # Extrair apenas o áudio (sem vídeo)
    subprocess.call(['ffmpeg', '-i', arquivo_entrada, '-vn', '-acodec', 'pcm_s16le', '-y', arquivo_audio_saida])

if __name__ == '__main__':
    arquivo_entrada = 'Elaboração_2025_Lucilene_Lulu.mp4'
    arquivo_video_saida = 'Elaboração_2025_Lucilene_Lulu_video.mp4'
    arquivo_audio_saida = 'Elaboração_2025_Lucilene_Lulu_audio.wav'
    separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida)



'''
# VERSAO CHAT-GPT 4o-MINI

import ffmpeg

def separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida):
  # Extrair apenas o vídeo (sem áudio)
  ffmpeg.input(arquivo_entrada).output(arquivo_video_saida, an=True, vcodec='copy').run()
  
  # Extrair apenas o áudio (sem vídeo)
  ffmpeg.input(arquivo_entrada).output(arquivo_audio_saida, vn=True, acodec='copy').run()

if __name__ == '__main__':
  arquivo_entrada = 'Aula_01.mp4'
  arquivo_video_saida = 'Aula_01_audio.mp4'
  arquivo_audio_saida = 'Aula_01_video.mp3'
  separar_audio_video(arquivo_entrada, arquivo_video_saida, arquivo_audio_saida)
'''
