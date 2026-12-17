from unittest.mock import patch

from django.test import SimpleTestCase

from .cek_papan import pilih_langkah_mudah, pilih_langkah_sulit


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
