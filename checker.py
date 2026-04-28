class AnagramChecker:
    def __init__(self):
        self.words = []

        with open("C:/Users/ohem4/OneDrive/מסמכים/Developer Institue/anagrams/sowpods.txt") as f:
            lines = f.readlines()
            for line in lines:
                clean_word = line.strip()
                self.words.append(clean_word)


    def is_valid_word(self, word):
         return word in self.words

    def get_anagrams(self,word):
            letters_of_word = sorted(word)
            anagrams = []
            for self_word in self.words:
                sorted_current = sorted(self_word)
                if sorted_current == letters_of_word:
                    anagrams.append(self_word)
            return anagrams
