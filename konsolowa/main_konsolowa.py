class Szyfr_cezara():
    def __init__(self, tekst, klucz):
        self.tekst = tekst
        try:
            self.klucz = int(klucz)
        except ValueError:
            self.klucz = 0

    def szyfrowanie_tekstu(self):
        zaszyfrowany_tekst = ""

        for znak in self.tekst:
            if znak.isalpha():
                start = ord('a') if znak.islower() else ord('A')
                zaszyfrowany_znak = chr((ord(znak) - start + self.klucz) % 26 + start)
                zaszyfrowany_tekst += zaszyfrowany_znak
            else:
                zaszyfrowany_tekst += znak
        return zaszyfrowany_tekst


tekst = input("Podaj tekst jawny: ")
klucz = input("Podaj klucz szyfrowania: ").strip()
szyfr = Szyfr_cezara(tekst, klucz)
wynik = szyfr.szyfrowanie_tekstu()
print(f"Tekst jawny: {tekst}")
print(f"Tekst zaszyfrowany: {wynik}")
