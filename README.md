# Sentiment Analysis with Hugging Face Transformers

A minimal script that performs sentiment analysis on text using Hugging Face's `transformers` pipeline, running entirely on CPU.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-yellow)

---

## 🇬🇧 English

### Overview
This script uses Hugging Face's pre-trained sentiment-analysis pipeline to classify a given sentence as positive or negative, along with a confidence score. It runs on CPU by default, avoiding the need for a CUDA-compatible GPU.

### Requirements
- Python 3.10 or higher
- `transformers`
- `torch` (or `tensorflow`, depending on your backend)

### Installation
```bash
pip install transformers torch
```

### Usage
```bash
python sentiment_analysis.py
```

The script analyzes the sentence `"I love coding"` and prints the predicted sentiment label along with a confidence score.

### How it works
`pipeline("sentiment-analysis", device=-1)` loads a pre-trained transformer model for sentiment classification. Setting `device=-1` explicitly forces the model to run on CPU rather than GPU, which prevents CUDA-related errors on machines without a compatible graphics card.

Note: This project was developed with AI assistance as part of my learning process

---

## 🇩🇪 Deutsch

### Überblick
Dieses Skript verwendet die vortrainierte Sentiment-Analysis-Pipeline von Hugging Face, um einen gegebenen Satz als positiv oder negativ zu klassifizieren, zusammen mit einem Konfidenzwert. Es läuft standardmäßig auf der CPU, wodurch keine CUDA-kompatible GPU benötigt wird.

### Voraussetzungen
- Python 3.10 oder höher
- `transformers`
- `torch` (oder `tensorflow`, je nach verwendetem Backend)

### Installation
```bash
pip install transformers torch
```

### Verwendung
```bash
python sentiment_analysis.py
```

Das Skript analysiert den Satz `"I love coding"` und gibt das vorhergesagte Sentiment-Label zusammen mit einem Konfidenzwert aus.

### Funktionsweise
`pipeline("sentiment-analysis", device=-1)` lädt ein vortrainiertes Transformer-Modell zur Sentiment-Klassifizierung. Durch `device=-1` wird das Modell ausdrücklich gezwungen, auf der CPU statt der GPU zu laufen, wodurch CUDA-bezogene Fehler auf Rechnern ohne kompatible Grafikkarte vermieden werden.

Hinweis Dieses Projekt wurde im Rahmen meines Lernprozesses mit KI-Unterstützung entwickelt

---

## 🇹🇷 Türkçe

### Genel Bakış
Bu script, Hugging Face'in önceden eğitilmiş sentiment-analysis (duygu analizi) pipeline'ını kullanarak verilen bir cümleyi pozitif veya negatif olarak sınıflandırır, bir güven skoru (confidence score) ile birlikte. Varsayılan olarak CPU üzerinde çalışır, bu sayede CUDA uyumlu bir ekran kartına ihtiyaç duymaz.

### Gereksinimler
- Python 3.10 veya üzeri
- `transformers`
- `torch` (veya kullandığın backend'e göre `tensorflow`)

### Kurulum
```bash
pip install transformers torch
```

### Kullanım
```bash
python sentiment_analysis.py
```

Script, `"I love coding"` cümlesini analiz eder ve tahmin edilen duygu etiketini bir güven skoruyla birlikte ekrana yazdırır.

### Nasıl çalışır?
`pipeline("sentiment-analysis", device=-1)`, duygu sınıflandırması için önceden eğitilmiş bir transformer modelini yükler. `device=-1` ayarı, modelin GPU yerine açıkça CPU üzerinde çalışmasını sağlar, bu da uyumlu bir ekran kartı olmayan makinelerde CUDA ile ilgili hataları önler.

Not Bu proje öğrenme sürecimin bir parçası olarak yapay zeka desteğiyle geliştirilmiştir
