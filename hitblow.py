import random


def judge(secret, guess):
    """secret と guess（同じ桁数の文字列）を比べて (hit, blow) を返す。

    hit  … 数字も位置も合っている個数
    blow … 数字は含まれるが位置が違う個数
    """
    hits = [1 if s == g else 0 for s, g in zip(secret, guess)]
    common = sum(min(secret.count(d), guess.count(d)) for d in set(guess))
    return hits, common - sum(hits)


def make_secret(digits=3):
    """重複なしの digits 桁の答えを作る（先頭 0 もありとする）。"""
    return "".join(random.sample("0123456789", digits))


def play(digits=3):
    secret = make_secret(digits)
    print(f"Hit & Blow: {digits} 桁の数字を当ててね（重複なし）")
    tries = 0
    while True:
        guess = input("予想 > ").strip()
        if len(guess) != digits or not guess.isdigit():
            print(f"{digits} 桁の数字で入力してね")
            continue
        tries += 1
        hit, blow = judge(secret, guess)
        print(f"  Hit={hit}  Blow={blow}")
        if sum(hit) == digits:
            print(f"正解！ {tries} 回で当たり（答え {secret}）")
            break


if __name__ == "__main__":
    play()
