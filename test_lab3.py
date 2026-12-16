import unittest
from unittest.mock import patch, Mock
from lab3 import (
    Controller,
    TriangleCalculator,
    TriangleDatabase,
    IUserInterface,
    IExternalService,
)


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.calc = TriangleCalculator()
        self.db = TriangleDatabase(":memory:")

        self.mock_ui = Mock(spec=IUserInterface)
        self.mock_email = Mock(spec=IExternalService)

        self.controller = Controller(
            self.mock_ui, self.db, self.calc, self.mock_email
        )

    def tearDown(self):
        self.db.close()

    def test_integration_controller_and_database(self):
        self.mock_ui.get_input.return_value = (3.0, 4.0, 5.0)

        result1 = self.controller.process_request()
        self.assertEqual(result1, "Вычислено: разносторонний")

        result2 = self.controller.process_request()
        self.assertEqual(result2, "Из БД: разносторонний")

    def test_integration_controller_and_calculator(self):
        self.mock_ui.get_input.return_value = (5.0, 5.0, 5.0)
        result = self.controller.process_request()
        self.assertEqual(result, "Вычислено: равносторонний")

    def test_integration_controller_and_external_service(self):
        self.mock_ui.get_input.return_value = (3.0, 4.0, 5.0)
        self.controller.process_request()
        self.mock_email.send_data.assert_called_once_with(
            "Вычислено: разносторонний"
        )

    @patch("lab3.TriangleDatabase.add_result")
    def test_controller_calls_add_result(self, mock_add_result):
        self.mock_ui.get_input.return_value = (6.0, 7.0, 8.0)
        self.controller.process_request()
        mock_add_result.assert_called_once_with(
            6.0, 7.0, 8.0, "разносторонний", ""
        )

    def test_external_service_is_abstract(self):
        with self.assertRaises(TypeError):
            IExternalService()


if __name__ == "__main__":
    unittest.main()