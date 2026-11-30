# Estadisticas de texto: palabras, oraciones, frecuencia
import re
from collections import Counter

def text_stats(text: str) -> dict:
    words = re.findall(r'[a-zA-Zaeiouu0-9]+', text.lower())
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    return {
        'chars': len(text),
        'words': len(words),
        'sentences': len(sentences),
        'unique_words': len(set(words)),
        'top_5': Counter(words).most_common(5),
        'avg_word_len': round(sum(len(w) for w in words) / len(words), 2) if words else 0,
    }

sample = "El cielo es azul. El mar tambien es azul. Me gusta el azul."
print(text_stats(sample))
