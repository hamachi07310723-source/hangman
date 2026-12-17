#文字列を１文字ずつ区切ってリスト化する
#文字数だけアンダーバーを書く
#当てる人がinputでアルファベットを入力する
#同じ文字のところを公開する
#→一つもなければカウントを進める

#絵を進ませる課題
def count1():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　 ○")
    print(" |　　　 ")
    print(" |")
    print(" |")
    print("／＼")

def count2():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　 ○")
    print(" |　　　 ⬜︎")
    print(" |")
    print(" |")
    print("／＼")

def count3():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　\○")
    print(" |　　　 ⬜︎")
    print(" |")
    print(" |")
    print("／＼")

def count4():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　\○ /")
    print(" |　　　 ⬜︎")
    print(" |")
    print(" |")
    print("／＼")

def count5():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　\○ /")
    print(" |　　　 ⬜︎")
    print(" |     /")
    print(" |")
    print("／＼")

def count6():
    print("外れたのでカウントを進める")
    print("　＿＿＿＿")
    print(" |/　　　|")
    print(" |　　　\● /")
    print(" |　　　 ⬜︎")
    print(" |     /  \\ ")
    print(" |")
    print("／＼")

    print("あなたは首を絞められて踠く")
    exit()

class counts:
    def __init__(self, *funcs):
        self.funcs = iter(funcs)

    def __call__(self, *args, **kwargs):
        func = next(self.funcs, None)
        if func is not None:
            return func(*args, **kwargs)

# 関数をグループにまとめる
count = counts(count1, count2, count3, count4, count5, count6)




print("これよりゲームを始める")
input("next>>")
print("一人のプレイヤーが英単語を入力し、")
input("next>>")
print("もう一人のプレイヤーがアルファベットを１つ入力する。")
input("next>>")
print("その文字が入っていれば公開される。")
input("next>>")
print("6回情報を公開できなければ敗北する。")
input("next>>")
print("敗者はその着けている首輪が締まる。")
input("next>>")
brank =  [" ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " "]
brank2 = [" ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " "]
while True:
    print("英単語を入力してください")
    word = input("但し20字以下とする")
    number = len(word)
    if word.isalpha() and word.isascii() and number <= 20:
        number = len(word)
        letters = list(word)
        for i in range(20):
            print(" ")
        print("文字列が決定されました")
        for i in range(number):
            brank[i] = "_"
            brank2[i] = "_"
        break

print(*brank, sep = " ")

while [x for x in brank if x != " "] != [x for x in letters if x != " "]:
    while True:
        letter = input("アルファベットを1つ入力してください")
        if letter.isalpha and letter.isascii and len(letter) == 1:
            for i in range(number):    
                if letter.lower() == letters[i].lower(): #入力がi番めと同じなら〜
                    brank[i] = letters[i]                #i番めを埋める
            if brank == brank2:         #回答欄が更新されなかったとき→外したとき
                count()
            else:                       #回答欄が更新されたとき、コピーも更新する
                print(*brank, sep = " ")
                brank2[:] = brank

            break   

print("出題者は首を絞められ踠く")

#お題決定
#while リストが正解と一致するまで
#アルファベット入力
#リストを更新
#正解か判定
#間違ったらカウントを進める