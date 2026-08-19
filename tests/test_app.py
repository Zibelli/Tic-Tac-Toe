import unittest

import main


class GameRoutesTestCase(unittest.TestCase):
    def setUp(self):
        self.client = main.app.test_client()
        self.client.post("/reset")

    def test_index_is_available(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

    def test_valid_move_updates_the_board(self):
        response = self.client.post("/game", data={"cell_index": "0"})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(main.game_state[0], main.X)
        self.assertEqual(main.turn, main.O)

    def test_missing_cell_index_is_rejected(self):
        response = self.client.post("/game", data={})

        self.assertEqual(response.status_code, 400)

    def test_non_numeric_cell_index_is_rejected(self):
        response = self.client.post("/game", data={"cell_index": "invalid"})

        self.assertEqual(response.status_code, 400)

    def test_negative_cell_index_is_rejected(self):
        response = self.client.post("/game", data={"cell_index": "-1"})

        self.assertEqual(response.status_code, 400)

    def test_out_of_range_cell_index_is_rejected(self):
        response = self.client.post("/game", data={"cell_index": "9"})

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
