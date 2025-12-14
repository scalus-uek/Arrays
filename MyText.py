def wordsNum(sentence):
    return len(sentence.split(' '))

def sortSentence(sentence):
    return sorted(sentence.split(' '), key=len, reverse=True)

def sortSentenceAlphabetically(sentence):
    return sorted(sentence.split(' '))

