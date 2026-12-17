#word = input("アルファベットで単語を入力してください")
#split.

#文字列を１文字ずつ区切ってリスト化する
#文字数だけアンダーバーを書く
#当てる人がinputでアルファベットを入力する
#同じ文字のところを公開する
#→一つもなければカウントを進める

#絵を進ませる課題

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
brank = [" ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " ", " "," ", " "]
while True:
    print("英単語を小文字で入力してください")
    word = input("但し20字以下とする")
    number = len(word)
    if word.isalpha() and word.isascii() and number <= 20:
        number = len(word)
        letters = list(word)
        print("文字列が決定されました")
        for i in range(number):
            brank[i] = "_"
        break

while True:
    print(*brank, sep = " ")
    letter = input("アルファベットを1つ入力してください")
    if letter.isalpha and letter.isascii and len(letter) == 1:
        break
#入力文字数のカウント
#入力文字がアルファベットか判定
#大文字に揃える
