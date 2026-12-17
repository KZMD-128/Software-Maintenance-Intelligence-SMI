# đếm các text tồn tại
def fit (document): # document ở đây là toàn bộ Dictionary
    repeater = {}
    for text in document:
        tokens = text.split()
        for token in tokens:
            if token not in repeater:
                repeater[token] = 0
    return repeater

# chuyển đổi text sang vector
def transform(document, repeater):
    vocabulary = []
    for text in document:
        tokens = text.split()
        Xvector = repeater.copy()
        for token in tokens:
            if (token in Xvector):
                Xvector[token]  += 1
        vocabulary.append(list(Xvector.values()))
    return vocabulary