english_words = {
    "TIGRE": "TIGER",
    "GORILA": "GORILLA",
    "RINOCERONTE": "RHINOCEROS",
    "MACACO": "MONKEY",
    "BORBOLETA": "BUTTERFLY"
}
print("****"*30)
word = str(input("qual a palavra vc deseja pesquisar para a tradução: ")).upper()
print("****"*30)
if word in english_words:
    print(f" a tradução de {word} é {english_words[word]}")
print("****"*30)
           