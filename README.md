# Projekt Brain z cyklu filmów "Własny LLM" na kanale Fundamental AI:

https://youtube.com/playlist?list=PLbobwDjwxDAc

Cykl jest projektem edukacyjnym - warsztatem z tworzenia dużego modelu językowego (LLM) w warunkach domowych.

Repozytorium zawiera kod źródłowy pisany podczas odcinków cyklu w konwencji nazewnictwa Brain i numer odcinka.

Odcinek 1:
Film: https://youtu.be/Z_t0NTQpBHs

Odcinek 2:
Film: https://youtu.be/49St9mxUDcE

Odcinek 3: 
Film: https://youtu.be/riiu2GjKzFk
Kod: https://github.com/ePortfel/Brain/tree/main/Brain3

# Informacja o danych treningowych

Repozytorium nie zawiera ani nie redystrybuuje zbioru danych treningowych. Skrypt ładujący (`data.py`) pobiera rekordy strumieniowo bezpośrednio z Hugging Face w trakcie działania i zapisuje lokalny wycinek na dysku.

* **Zbiór użyty w projekcie:** [`karpathy/tinystories-gpt4-clean`](https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean) (podzbiór `train`)
* **Lokalne modyfikacje w `data.py`:** przekształca zbiór tak, aby pojedyncze wiersze nie zawierały znaków podziału linii.
* **Oryginalny zbiór źródłowy:** [`roneneldan/TinyStories`](https://huggingface.co/datasets/roneneldan/TinyStories)
* **Licencja zbioru:** [Community Data License Agreement – Sharing, Version 1.0 (`CDLA-Sharing-1.0`)](https://cdla.dev/sharing-1-0/)

Bazowy zbiór danych jest udostępniany na licencji CDLA-Sharing-1.0. Każda redystrybucja samego zbioru lub jego zmodyfikowanych wersji (*Enhanced Data*) musi spełniać warunki CDLA-Sharing-1.0, w tym zachowanie niniejszej noty atrybucyjnej oraz odniesienia do licencji.

Oryginalne opracowanie:
> Eldan, R., & Li, Y. (2023). *TinyStories: How Small Can Language Models Be and Still Speak Coherent English?* arXiv:2305.07759.
https://arxiv.org/abs/2305.07759
