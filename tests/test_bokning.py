# Automatiserade tester för grupprumstjänsten.
# Samma regel som i testfallen – nu som kod som en dator kan köra.
# Körs med: python3 -m pytest -q

MAX_TIMMAR = 4


def bokning_ar_giltig(timmar):
    """En bokning måste vara längre än 0 och högst MAX_TIMMAR timmar."""
    return 0 < timmar <= MAX_TIMMAR


def test_bokning_pa_fyra_timmar_godkanns():
    assert bokning_ar_giltig(4)


def test_bokning_pa_fem_timmar_nekas():
    assert not bokning_ar_giltig(5)


def test_bokning_pa_noll_timmar_nekas():
    assert not bokning_ar_giltig(0)
