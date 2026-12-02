"""Assignment 3: Strings - Name Formatter and Report Builder."""


def format_name(raw: str) -> str:


    return raw.strip().title()


def is_valid_email(email: str) -> bool:

    if email.count("@") != 1:
        return False

    before, after = email.split("@")
    return len(before) >= 1 and "." in after


def truncate(text: str, max_len: int, suffix: str = "...") -> str:

    if max_len <= len(suffix):
        raise ValueError("max_len must be longer than the suffix")

    if len(text) <= max_len:
        return text
    return text[: max_len - len(suffix)] + suffix


def extract_domain(email: str) -> str:

    return email.split("@")[-1]


def build_trainee_table(names: list[str], emails: list[str], scores: list[int]) -> str:

    if len(names) != len(emails) or len(names) != len(scores):
        raise ValueError("The three lists must be the same length")

    # < means left-align, > means right-align, the number is the width.
    lines = [
        f"{'Rank':>4} {'Name':<18} {'Email':<25} {'Score':>5}",
        f"{'-' * 4} {'-' * 18} {'-' * 25} {'-' * 5}",
    ]

    for i in range(len(names)):
        lines.append(f"{i + 1:>4} {names[i]:<18} {emails[i]:<25} {scores[i]:>5}")

    # join() puts all the lines together with a new line between each.
    return "\n".join(lines)


print(format_name("ALICE SMITH"))


print(is_valid_email("a@b.com"))


print(truncate("Hello World", 8))

print(
    build_trainee_table(
        ["Alice Smith", "Bob Jones"],
        ["alice@ust.com", "bob@gmail.com"],
        [92, 55],
    )
)
