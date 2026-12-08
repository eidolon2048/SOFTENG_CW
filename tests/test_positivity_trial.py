"""pytest trial: checks the NSS positivity formula against a published value."""


def positivity(option1, option2, responses):
    return round((option1 + option2) / responses * 100, 1)


def test_positivity_matches_published_nss_value():
    # Computer science, Q01, NSS 2026: 22 + 104 positive out of 140 responses = 90.0%
    assert positivity(22, 104, 140) == 90.0
