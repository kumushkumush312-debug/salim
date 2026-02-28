import wikipedia
wikipedia.set_lang("uz")

matn=wikipedia.summary("O`zbekiston")
print(matn)