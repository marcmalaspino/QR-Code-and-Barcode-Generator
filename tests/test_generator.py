import os

import pytest
from PIL import Image

import generator

def test_make_qr_creates_file(tmp_path):
    path = generator.make_qr("hello", str(tmp_path), "qr_test")
    assert os.path.exists(path)

def test_larger_box_size_makes_larger_image(tmp_path):
    small = generator.make_qr("hello", str(tmp_path), "small", box_size=5)
    large = generator.make_qr("hello", str(tmp_path), "large", box_size=10)
    assert Image.open(large).width > Image.open(small).width


@pytest.mark.xfail(
    strict=True,
    reason="Known bug: python-barcode adds .png itself, so the returned path doesn't exist",
)
def test_make_barcode_returns_existing_path(tmp_path):
    path = generator.make_barcode("hello", str(tmp_path), "bc_test")
    assert os.path.exists(path)