from pathlib import Path
import check_docs

ROOT = Path(__file__).resolve().parents[1]

def test_checker_passes():
    assert check_docs.check() == []

def test_readme_disclaimer_present():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Legal and authorised testing only" in text
    assert "written permission" in text

def test_readme_honest_status():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "no security certification" in text
    assert "learning security in public" in text

def test_seven_phases_exist():
    assert len(list((ROOT / "phases").glob("*.md"))) == 7

def test_each_phase_has_gate():
    for phase in (ROOT / "phases").glob("*.md"):
        assert "## Gate" in phase.read_text(encoding="utf-8")

def test_each_phase_has_defender_view():
    for phase in (ROOT / "phases").glob("*.md"):
        assert "## Defender view" in phase.read_text(encoding="utf-8")

def test_five_tracks_exist():
    assert len(list((ROOT / "specialisations").glob("*.md"))) == 5

def test_ai_track_present():
    text = (ROOT / "specialisations" / "track-d-ai-llm-security.md").read_text(encoding="utf-8")
    assert "prompt injection" in text

def test_five_diagrams_have_mermaid():
    diagrams = list((ROOT / "diagrams").glob("*.md"))
    assert len(diagrams) == 5
    for diagram in diagrams:
        assert "```mermaid" in diagram.read_text(encoding="utf-8")

def test_no_em_dash_in_markdown():
    for path in check_docs.markdown_files():
        text = path.read_text(encoding="utf-8")
        assert "\u2014" not in text
        assert "\u2013" not in text

def test_internal_links_exist():
    for path in check_docs.markdown_files():
        for link in check_docs.internal_links(path.read_text(encoding="utf-8")):
            assert (path.parent / link.split("#")[0]).resolve().exists(), link

def test_resources_official_domains_only():
    text = (ROOT / "resources" / "official-links.md").read_text(encoding="utf-8")
    for domain in ["owasp.org", "attack.mitre.org", "portswigger.net", "tryhackme.com", "picoctf.org"]:
        assert domain in text
