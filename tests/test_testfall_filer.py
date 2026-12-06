# Kontrollerar att alla filer i testfall/ följer överenskommelsen i README:
# minst två testfall, och varje testfall på formen "TC<nummer>: <text>".

import pathlib
import re

import pytest

TESTFALL_MAPP = pathlib.Path(__file__).resolve().parent.parent / "testfall"
TESTFALL_RAD = re.compile(r"^TC\d+:\s*\S")

FILER = sorted(TESTFALL_MAPP.glob("*.md"))


def test_det_finns_testfallsfiler():
    assert FILER, "Mappen testfall/ ska innehålla minst en .md-fil."


@pytest.mark.parametrize("fil", FILER, ids=[f.name for f in FILER])
def test_filen_har_minst_tva_testfall(fil):
    rader = fil.read_text(encoding="utf-8").splitlines()
    testfall = [r for r in rader if TESTFALL_RAD.match(r.strip())]
    assert len(testfall) >= 2, (
        f"{fil.name} har {len(testfall)} testfall. Skriv minst två rader "
        f"som börjar med TC och ett nummer, t.ex. 'TC1: En bokning på fyra timmar godkänns.'"
    )


@pytest.mark.parametrize("fil", FILER, ids=[f.name for f in FILER])
def test_filnamnet_har_inga_mellanslag(fil):
    assert " " not in fil.name, f"Filnamnet '{fil.name}' innehåller mellanslag. Använd ditt GitHub-namn."
