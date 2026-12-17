"""現代の仕事を祖母に一行で説明する試みの記録。

データアナリストという仕事は、名前だけ聞くと祖母には
遠い世界の話に聞こえる。そこで数字を読む仕事を、
店の帳簿とお菓子の売れ行きという身近な比喩に置き換えた。
紅茶の葉で運勢を読むように数字を読み、どのお菓子が
売れてどれを仕入れすぎたかを店主に伝える。それが仕事だ。
プログラムは語数が25語以内であること、一文であること、
祖母への呼びかけで始まることを確かめてから書き出す。
出力先は /output/entry.txt で、形式は一行の英文である。
開始後の再著者化では、祖母の返事を想像するヘルパーを
加えた。説明は、聞き手の反応まで含めて初めて完成する。
"""

from pathlib import Path

ENTRY = (
    "Grandma, I read the shop's numbers like tea leaves, tell the boss "
    "which biscuits sell, and get paid for usually being right about snacks."
)


def word_count(text: str) -> int:
    """Count the words in the one-line job explanation.

    The bounty caps the line at 25 words, so the count is
    taken on the exact text that will be written out, not
    on a draft: splitting on whitespace is how a reader,
    and the house judge, will measure the line's length.
    """
    return len(text.split())


def job_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the line's shape.

    The signature mixes the word count with the character
    length, so two drafts that differ in either size
    produce different labels at a glance.
    """
    words = len(text.split())
    return f"grandma-{len(text)}c-{words}w"


def audience_note() -> str:
    """Return a short note on who the line is written for.

    The line only works if a grandmother with no office
    experience can picture the job at once, so the note
    pins the audience down: plain words, a shop, snacks.
    If she would need a second sentence to get it, the
    explanation has failed before the joke even starts.
    """
    return "Written for a grandmother, in plain shop words, no second sentence needed."


def grandmas_reply() -> str:
    """Imagine the reply the line is designed to earn.

    A job explanation has succeeded when the grandmother can
    repeat it back at the market as gossip, so the imagined
    reply has her translating the analyst into village terms:
    the one who knows which biscuits to order before they run
    out, which is the whole job in one market-ready sentence.
    """
    return "So you are the one who knows which biscuits to order before they run out. Sensible job."


def main() -> None:
    # Verify the word cap, the single sentence and the grandma opening.
    count = word_count(ENTRY)
    assert count <= 25, count
    assert ENTRY.startswith("Grandma,")
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({count} words)")
    print(audience_note())
    print(grandmas_reply())


if __name__ == "__main__":
    main()
