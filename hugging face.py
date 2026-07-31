from transformers import pipeline

# Setting 'device' to -1 forces CPU usage instead of GPU.
# This avoids CUDA errors on machines without a compatible GPU.
sentiment_analyzer = pipeline("sentiment-analysis", device=-1)

sentence = "i love codding"
result = sentiment_analyzer(sentence)
print(result)
