from transformers import pipeline

# 'device' kısmını -1 yaparsan ekran kartını değil işlemciyi (CPU) kullanır.
# Bu sayede CUDA hatası almazsın.
analizci = pipeline("sentiment-analysis", device=-1)

cumle = "I love coding with my RTX 5060!"
sonuc = analizci(cumle)

print(sonuc)
