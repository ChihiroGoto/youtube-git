print("こんにちは！") # print関数

apple_price = 100 # 変数へ代入
print(apple_price)

apple_price = 120
print(apple_price)

x = 10
y = 100
x = y
print(x)

apple_price = 100
a_type = type(apple_price) # 型のタイプを調べる

name = "櫻"
n_type = type(name)

weight = 46.6
w_type = type(weight)

print(a_type,n_type,w_type) # 型の表示

math = 82
japanese = 74
english = 69
avg_score = ( math + japanese + english) / 3
print(avg_score) # 3つの平均

x = 100
y = 2
z = x / y # 0で割るとエラー
print(z)

print(46 % 7) # あまりが表示される

surname = "小池" #文字列の結合
given_name = "美波"
full_name = surname + given_name
print(full_name)

price = 100 # 変数埋め込み
text = f"この商品は{price}円です"
print(text)

scores = [82, 74, 60, 92, 70]
avg_score = sum(scores) / len(scores)
print(avg_score)

prices = {"バナナ": 250,"みかん": 300,"いちご": 500}
#辞書

result = prices["みかん"]
print(result)

prices["ぶどう"] = 400
print(prices)

prices["バナナ"] = 200
print(prices)

prices = {"バナナ": 250, "みかん": 300, "バナナ":500}
print(prices)

pr = {"バナナ": 250,"みかん": 300,"いちご": 500}
fruits = list(pr.values())
print(fruits)

# 練習1－1
scores = {"数学": 82, "国語": 74, "英語": 60, "理科": 92, "社会": 70}

x = scores["理科"]
y = scores["社会"]
c = x - y

print(f"{c}点") # 変数埋め込み

# 練習1－2

av = list(scores.values())
avv = sum(av) / len(av)
print(f"{avv}点")

# if-elif文
prefecture = "パリ"

if prefecture == "東京":
    print("日本の首都です")
elif prefecture == "ワシントン":
    print("アメリカの首都です")
    
# if-else
number = 7
if number % 2 == 0: # 偶数を求める式２で割り切れる
    print("偶数です")
else:
    print("奇数です")
    
# for文 リスト
names = ["小池", "武元", "中嶋"]

for x in names:
    print(f"{x}さん")
    
# for文 辞書
scores = {"数学" : 82, "国語" : 74, "英語" : 60, "理科" : 92, "社会" : 70}

for k, v in scores.items():
    print(f"{k}は{v}点です")
    
# for文 range
for i in range(1,11):
    print(i)

# 練習問題2‐1

year = 2024

if year % 400  == 0:
    print("うるう年です")

elif year % 100 == 0:
    print("平年です")
    
elif year % 4 == 0:
    print("うるう年です")
    
else:
    print("平年です")



