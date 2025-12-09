import google.generativeai as genai
import os

# API KEY'İNİ BURAYA YAZ (Tırnak içine)
api_key = "AIzaSyDWqj_N5-VfD6hV7guYorcXRl0mR3-KdnA" 

genai.configure(api_key=api_key)

print("Kullanılabilir Modeller Listeleniyor...")
for m in genai.list_models():
  if 'generateContent' in m.supported_generation_methods:
    print(m.name)