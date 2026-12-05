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


def test_make_barcode_returns_existing_path(tmp_path):
    path = generator.make_barcode("hello", str(tmp_path), "bc_test")
    assert os.path.exists(path)

def test_qr_rejects_empty_text(tmp_path):
    with pytest.raises(ValueError):
        generator.make_qr("", str(tmp_path),"x")

def test_qr_rejects_missing_folder(tmp_path):
    with pytest.raises(ValueError):
        generator.make_qr("hello", str(tmp_path / "nope"), "x")

@pytest.mark.parametrize("bad_size", ["5000", "0", "abc", "-5", "41"])
def test_qr_rejects_bad_size(tmp_path, bad_size):
    with pytest.raises(ValueError):
        generator.make_qr("hello", str(tmp_path), "x", box_size=bad_size)


def test_blank_size_uses_default():
    assert generator.parse_box_size("") == generator.DEFAULT_BOX_SIZE


def test_existing_file_not_overwritten_by_default(tmp_path):
    generator.make_qr("hello", str(tmp_path), "dup")
    with pytest.raises(FileExistsError):
        generator.make_qr("hello", str(tmp_path), "dup")


def test_existing_file_can_be_overwritten_when_allowed(tmp_path):
    generator.make_qr("hello", str(tmp_path), "dup")
    path = generator.make_qr("hello", str(tmp_path), "dup", overwrite=True)
    assert os.path.exists(path)


def test_filename_with_slash_rejected(tmp_path):
    with pytest.raises(ValueError):
        generator.make_qr("hello", str(tmp_path), "../escape")


def test_barcode_rejects_empty_text(tmp_path):
    with pytest.raises(ValueError):
        generator.make_barcode("", str(tmp_path), "x")

def test_read_entries_skips_blank_lines(tmp_path):
    list_file = tmp_path / "list.txt"
    list_file.write_text("one\n\n  two  \n")
    assert generator.read_entries(str(list_file)) == ["one", "two"]


def test_batch_creates_numbered_qr_files(tmp_path):
    created, skipped = generator.make_batch(["a", "b", "c"], "QR Code", str(tmp_path))
    assert len(created) == 3
    assert skipped == []
    assert all(os.path.exists(p) for p in created)
    assert os.path.basename(created[0]) == "code_001.png"


def test_batch_creates_barcodes(tmp_path):
    created, skipped = generator.make_batch(["a", "b"], "Barcode", str(tmp_path))
    assert len(created) == 2
    assert all(os.path.exists(p) for p in created)


def test_batch_skips_existing_files(tmp_path):
    generator.make_qr("x", str(tmp_path), "code_002")
    created, skipped = generator.make_batch(["a", "b", "c"], "QR Code", str(tmp_path))
    assert len(created) == 2
    assert len(skipped) == 1
    assert skipped[0][0] == 2


def test_batch_rejects_empty_list(tmp_path):
    with pytest.raises(ValueError):
        generator.make_batch([], "QR Code", str(tmp_path))


def test_batch_rejects_too_many_entries(tmp_path):
    with pytest.raises(ValueError):
        generator.make_batch(["x"] * (generator.MAX_BATCH + 1), "QR Code", str(tmp_path))


def test_batch_rejects_missing_folder(tmp_path):
    with pytest.raises(ValueError):
        generator.make_batch(["a"], "QR Code", str(tmp_path / "nope"))


def test_batch_rejects_bad_size(tmp_path):
    with pytest.raises(ValueError):
        generator.make_batch(["a"], "QR Code", str(tmp_path), box_size="5000")


def test_batch_rejects_unknown_type(tmp_path):
    with pytest.raises(ValueError):
        generator.make_batch(["a"], "", str(tmp_path))