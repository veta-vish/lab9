text1 = "python это язык программирования"
text2 = "python удобен для программирования"

# Множества слов, приведённых к нижнему регистру
words1 = set(text1.lower().split())
words2 = set(text2.lower().split())

# Пересечение множеств
common = words1 & words2

print(common)