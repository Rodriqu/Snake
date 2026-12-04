# Python Snake

Projekt z lipca 2019 (Python 3.7.2, pygame 1.9.4) napisany od zera podczas nauki, bez zewnętrznych bibliotek ML.

W środku są dwie wersje:
- Player Snake - zwykły snake, sterowanie lewą i prawą strzałką
- AI v1 Snake - prosty algorytm genetyczny napisany od podstaw (populacja 50 węży, wybór kierunku z DNA, krzyżowanie i mutacje)

Ciało węża jest na własnej liście jednokierunkowej (Node, Snake). Plansza, ruch i rysowanie w pygame są w klasie bazowej MainApp, po której dziedziczą PlayerApp i AIApp.

Uruchomienie:
pip install pygame
python "Player Snake/PlayerApp.py"
python "AI v1 Snake/AIApp_v1.py"

Prędkość zmienia się przez delay w preferences.py.
