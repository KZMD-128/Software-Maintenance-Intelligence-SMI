# đếm các text tồn tại
def fit (document): # tập hợp các văn bản để xây dựng Vocab
    repeater = {}
    for text in document: # mỗi text trong mỗi issue
        tokens = text.split()
        for token in tokens: # xét từng chữ trong câu
            if token not in repeater:
                repeater[token] = 0
    return repeater # tìm được

# chuyển đổi text sang vector
def transform(document, repeater):
    vocabulary = []
    for text in document:
        tokens = text.split()
        Xvector = repeater.copy()
        for token in tokens:
            if (token in Xvector):
                Xvector[token]  += 1
        vocabulary.append(list(Xvector.values())) # lấy các giá trị của key, sau đó biến nó thành list [1, 2, 3]
    return vocabulary

import math

# Mô hình cho Binary Logistic Regression
def predict(w, X, b):
    tong = 0
    for i in range(len(w)):
        tong += w[i] * X[i]
    tong += b
       tong = 1/(1 + math.exp(-tong)) # hàm Sigmoid    
    return tong
def training(y, X, b, learning_rate, epochs = 500):
    w = [0] * len(X[0])
    for i in range (epochs):
        dw = [0] * len(X[0])
        db = 0
        for j in range(len(X)): # quét từng hàng ngang
            y_predict = predict(w, X[j], b) # y dự đoán của hàng j , X ở hàng j chạy hết cột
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
# Dữ liệu hiện tại chưa đủ khả năng kiểm chứng dự đoán nhiều nhãn mục tiêu -> Ưu tiên softmax.
def softmax_predict(w, X, b): 
    # dự đoán cho toàn bộ target_labels luôn 
    # cần w để quét từng hàng (2 chiều)
    # cần X để tính từng tổng (1 chiều)
    # cần b để tính tổng kết từng hàng
    predict = []
    list_tong = []
    for i in range (len(w)): # quét từng hàng w (bug,spam,feature)
        tong = 0
        for j in range(len(w[0])): # quét từng cột w (app,crashes,...)
            tong += X[j] * w[i][j]
        tong += b[i]
        list_tong.append(tong) # tạo list [1,2,3] cho tổng để tính sau đó
    tong_e = 0
    for i in range(len(w)):
        tong_e += math.exp(list_tong[i]) # tính tổng e ^ -z 
    for i in range(len(w)):
        predict.append(math.exp(list_tong[i])/ tong_e) # tính y = e ^ z / tổng e ^ z(1,2,3,..)
    return predict

def softmax_training(X, target_labels, y, learning_rate, epochs = 500 ):
    w = [[0] * len(X[0]) for i in range (len(target_labels))]  # tạo 0 với mỗi hàng dọc, và chiều ngang với mỗi target labels 
    b = [0] * len(target_labels)  # tạo b với mỗi hàng target labels
    for i in range (epochs):
        dw = [0] * len(X[0]) for i in range(len(w))
        db = 0
        # để ở đây tại vì tính xét hết 3 cái nhóm luôn.
        for j in range(len(w)): # xét từng w nhóm (bug, spam, feature)
            for k in range(len(X)):  # xét từng hàng issues để tính tổng dw
                y_predict = softmax_predict(w, X[k], b) 
                # với X[k] dành cho 1 hàng, sau đó vào predict nó sẽ quét cột
                for e in range(len(X[0])):  # xét từng cột để tính được giá trị của nó  
                    dw[e] += (y_predict - y[k]) * X[e]
            for e in range(len(X[0])): # xét chia cho từng  dw        
                dw[e] /= len(X)
                db /= len(X)
                w[e] = w[e] - learning_rate * dw[e]
                b[e] = b[e] - learning_rate * db