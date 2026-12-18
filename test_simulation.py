from unittest import TestCase
from unittest.mock import Mock
from simulation import respond, ERROR


class Simulation(TestCase):
    def test_respond(self):
        client, tool = Mock(), Mock()
        create = client.chat.completions.create
        create.return_value.choices = []
        args = (client, "demo", [], [], tool)
        self.assertEqual(respond(*args)[0], ERROR)
        choice, call = Mock(), Mock()
        create.return_value.choices = [choice]
        choice.message.tool_calls = [call]
        call.function.name = "simular_chamado_ti"
        call.function.arguments = '{"descricao":"teste","departamento":"ti","prioridade":"alta"}'
        tool.return_value = '{"numero_ticket":"SIM-1"}'
        self.assertIn("Simulação local SIM-1", respond(*args)[0])
        create.side_effect = RuntimeError("private")
        self.assertEqual(respond(*args)[0], ERROR)
