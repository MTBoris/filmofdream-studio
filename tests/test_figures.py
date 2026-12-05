import figures


def test_every_figure_is_full_hd(tmp_path):
    for name in figures.FIGURES:
        out = figures.make(name, str(tmp_path / f"{name}.png"))
        from PIL import Image
        assert Image.open(out).size == (1920, 1080)
