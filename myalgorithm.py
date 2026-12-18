# đếm các text tồn tại
def fit (document): # tập hợp các văn bản để xây dựng Vocab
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

import math

# ĐÂY LÀ MÔ HÌNH  ONE-VS-REST
def predict(w, X, b):
    tong = 0
    for i in range(len(w)):
        tong += w[i] * X[i]
    tong += b
    tong = 1/(1 + math.exp(-tong))
    return tong
def training(y, X, b, w, learning_rate, epochs = 500):
    w = [0] * len(X[0])
    for i in range (epochs):
        dw = [0] * len(X[0])
        db = 0
        for j in range(len(X)): # quét từng hàng ngang
            y_predict = predict(w, X[j], b)
            # loss = - y * math.log(y_predict) - (1 - y) * math.log(1 - y_predict)
            for k in range(len(X[0])): # quét từng cột
                # mỗi cột đại diện cho 1 dw, 
                # mỗi hàng đại diện cho 1 y, 
                # mỗi giá trị X dùng để tính và cộng dồn dw cột đó
                dw[k] += (y_predict - y[j]) * X[j][k] 
            # vì db chỉ có 1 biến nên nằm ngoài
            db += (y_predict - y[j])
        # lặp lại lần nữa để chia từng dw, 
        # không bỏ vào trong vì chưa tính tổng xong.
        for j in range(len(X[0])):
            dw[j] /= len(X)
            w[j] -= dw[j] * learning_rate
        db /= len(X)
        b -= db * learning_rate
    return w, b