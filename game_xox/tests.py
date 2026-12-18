from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase

from .cek_papan import langkah, pilih_langkah_mudah, pilih_langkah_sulit

#memilih langkah/tingkat kesulitan permainan
class CpuDifficultyTests(SimpleTestCase):
    def test_easy_chooses_randomly_from_empty_cells(self):
        papan = ["O", "O", "", "X", "X", "", "", "", ""]

        with patch("game_xox.cek_papan.random.choice", return_value=8) as pilih:
            self.assertEqual(pilih_langkah_mudah(papan), 8)

        pilih.assert_called_once_with([2, 5, 6, 7, 8])

    def test_hard_takes_winning_move_before_blocking(self):
        papan = ["O", "O", "", "X", "X", "", "", "", ""]

        self.assertEqual(pilih_langkah_sulit(papan), 2)

    def test_hard_blocks_player_when_cpu_cannot_win(self):
        papan = ["X", "X", "", "O", "", "", "", "", ""]

        self.assertEqual(pilih_langkah_sulit(papan), 2)

    def test_difficulty_functions_return_none_when_board_is_full(self):
        papan = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]

        self.assertIsNone(pilih_langkah_mudah(papan))
        self.assertIsNone(pilih_langkah_sulit(papan))

#Memilih untuk bermain antar pemain dalam permainan
class TwoPlayerModeTests(SimpleTestCase):
    def setUp(self):
        self.request = SimpleNamespace(session={
            "papan": [""] * 9,
            "giliran": "X",
            "pemenang": None,
            "mode": "players",
        })

    def test_players_take_turns_without_cpu(self):
        langkah(self.request, 0)
        langkah(self.request, 1)

        self.assertEqual(self.request.session["papan"][:2], ["X", "O"])
        self.assertEqual(self.request.session["giliran"], "X")

    def test_winner_is_recorded_as_the_player_symbol(self):
        for indeks in (0, 3, 1, 4, 2):
            langkah(self.request, indeks)

        self.assertEqual(self.request.session["pemenang"], "Pemain (X)")
