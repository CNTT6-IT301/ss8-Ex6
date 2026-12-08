import io
import contextlib
from phat_ngay import Playlist, play_now


def tao_danh_sach(codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    return playlist


def test_bai_o_giua():
    playlist = tao_danh_sach(["ZM001", "ZM002", "ZM003", "ZM004"])
    assert play_now(playlist, "ZM003") is True
    assert playlist.to_text() == "ZM003 -> ZM001 -> ZM002 -> ZM004 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM004"


def test_bai_o_cuoi():
    playlist = tao_danh_sach(["ZM001", "ZM002", "ZM003", "ZM004"])
    assert play_now(playlist, "ZM004") is True
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> None"
    assert playlist.size == 4
    assert playlist.tail.value == "ZM003"
    playlist.add_last("ZM005")
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> ZM005 -> None"
    assert playlist.size == 5


def test_bai_da_o_dau():
    playlist = tao_danh_sach(["ZM001", "ZM002", "ZM003"])
    assert play_now(playlist, "ZM001") is True
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> None"
    assert playlist.size == 3
    assert playlist.tail.value == "ZM003"


def test_bai_khong_ton_tai():
    playlist = tao_danh_sach(["ZM001", "ZM002", "ZM003"])
    assert play_now(playlist, "ZM999") is False
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> None"
    assert playlist.size == 3
    assert playlist.tail.value == "ZM003"


def test_danh_sach_rong():
    playlist = Playlist()
    assert play_now(playlist, "ZM001") is False
    assert playlist.head is None
    assert playlist.tail is None
    assert playlist.size == 0
