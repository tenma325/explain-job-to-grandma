"""データアナリストの仕事を、祖母の台所の言葉に翻訳する。

職業名は翻訳なしでは届かない。「データを分析します」は
祖母にとって外国語も同然だが、「店の数字を読んで、どの
ビスケットが売れるか店主に教える仕事」と言えば即座に
絵が浮かぶ。この一行はその翻訳を実行したもので、数字を
読む行為を紅茶の葉占いに喩え、予測の不確かさまで含めて
正直に伝えている。「だいたい当たる」という言い方が
笑いの核であり、同時に予測という仕事の本質でもある。
25語以内、一文、呼びかけから始まること。プログラムは
この三条件を数えて確かめてから /output/entry.txt に書く。
"""

from pathlib import Path

ENTRY = (
    "Grandma, I read the shop's numbers like tea leaves, tell the boss "
    "which biscuits sell, and get paid for usually being right about snacks."
)


def count_words(text: str) -> int:
    """Measure the line the way the bounty will measure it.

    Word counts are judged on the submitted text itself,
    so this helper splits the exact entry on whitespace
    rather than trusting any earlier draft's tally.
    """
    return len(text.split())


def label_for(text: str = ENTRY) -> str:
    """Compose a label from the line's length in chars and words.

    A draft that grows by a word or shrinks by a character
    earns a new label, which keeps experiments honest when
    several versions of the line are floating around.
    """
    return f"job-for-grandma:{len(text)}chars/{len(text.split())}words"


def who_it_is_for() -> str:
    """Name the reader the sentence was designed around.

    The test reader is a grandmother with deep knowledge of
    shops, weather and people, and no patience for office
    vocabulary: if she needs a follow-up question, the
    translation, not the grandmother, has failed.
    """
    return "Built for a grandmother: shop words only, no office vocabulary survives."


def her_likely_answer() -> str:
    """Write down the reply that would prove the line landed.

    Success sounds like gossip: the grandmother repeating
    the job at the market in her own words, as the person
    who knows which biscuits to order before they sell out.
    That retelling is the real acceptance test of the line.
    """
    return "Her version at the market: the one who knows which biscuits to order in time."


def main() -> None:
    total = count_words(ENTRY)
    assert total <= 25, total
    assert ENTRY.startswith("Grandma,")
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "\n" not in ENTRY
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry written ({total} words, {label_for()})")
    print(who_it_is_for())
    print(her_likely_answer())


if __name__ == "__main__":
    main()
