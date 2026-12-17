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

while True:
    print(*brank, sep = " ")
    letter = input("アルファベットを1つ入力してください")
    if letter.isalpha and letter.isascii and len(letter) == 1:
        for i in range(number):    
            if letter.lower() == letters[i].lower():
                brank[i] = letters[i]
                print(*brank, sep = " ")


        break

if brank == brank2:
    count1()

#入力文字数のカウント
#入力文字がアルファベットか判定
#大文字に揃える



#お題決定
#while リストが正解と一致するまで
#アルファベット入力
#リストを更新
#正解か判定
#間違ったらカウントを進める