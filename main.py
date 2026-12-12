"""Print one loading-screen tip for surviving everyday adult life.

The bounty asks for a single sentence of at most 25 words, in the
second person, in a fake-helpful voice with one clean turn. This
small program keeps the tip in one clearly named constant so it is
easy to review and count, then prints exactly that one line.
"""

# The entry itself: 18 words, one sentence. It opens as practical
# inbox advice, then turns -- most urgent mail is really just a
# loading screen for somebody else's emergency, so you can wait.
TIP = (
    "Tip: You don't need to answer every email today; "
    "some are just loading screens for other people's emergencies."
)


def main() -> None:
    """Print the single loading-screen tip."""
    print(TIP)


if __name__ == "__main__":
    main()
