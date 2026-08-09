stringInp = str(input()).lower()
wordsList = {}
word = ""
for index, chara in enumerate(stringInp):
    if (chara == " " or index == len(stringInp)-1):
        if chara != " ":
            word += chara
        if word in wordsList:
            wordsList[word] += 1
            word = ""
        else:
            wordsList[word] = 1
            word = ""
    else:
        word += chara
wordCount = sum(wordsList.values())
print("The number of words is", wordCount)
mostFreq = max(wordsList.values())
if mostFreq == 1:
    print("All words are unique!")
else:
    print("The most frequent word/s:")
    for i in wordsList.keys():
        if wordsList[i] == mostFreq:
            print(i)