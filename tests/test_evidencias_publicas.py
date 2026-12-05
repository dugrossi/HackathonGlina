"""Regressão do acesso à apresentação e à documentação sem cadastro."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_readme_link_do_pitch_e_roteiro():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    linha = next(linha for linha in readme.splitlines() if "**Vídeo pitch" in linha)
    assert "[Assista à apresentação do Meu Cartório no YouTube](https://youtu.be/rgT-EFvOS4c)" in linha
    assert "[roteiro de defesa e evidências](docs/roteiro-defesa.md)" in readme
    assert (ROOT / "docs" / "roteiro-defesa.md").is_file()
