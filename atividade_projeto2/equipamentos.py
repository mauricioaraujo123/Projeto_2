"""Sistema de Gestão de Equipamentos com OOP — Projeto 2, Técnicas de Programação.

⚠️ Restrições desta atividade:
- Use o que foi visto na Etapa 2: classes, herança, super(), métodos especiais,
  encapsulamento
- NÃO altere as assinaturas de métodos/classes já fornecidas
- Documente no diário de bordo qualquer uso de IA nesta atividade
"""


class Equipamento:
    """Classe base para equipamentos monitorados."""

    total_criados = 0

    def __init__(self, codigo: str, nome: str):
        pass  # ← implemente aqui (self.codigo, self.nome, self._leituras = [], incrementar total_criados)

    def registrar_leitura(self, valor: float) -> None:
        """Adiciona uma leitura ao histórico do equipamento."""
        pass  # ← implemente aqui

    def media_leituras(self) -> float:
        """Retorna a média das leituras registradas (0.0 se não houver nenhuma)."""
        pass  # ← implemente aqui

    def __str__(self):
        pass  # ← implemente aqui

    def __repr__(self):
        pass  # ← implemente aqui

    def __eq__(self, outro):
        pass  # ← implemente aqui

    def __len__(self):
        pass  # ← implemente aqui


class SensorTemperatura(Equipamento):
    """Equipamento especializado em leituras de temperatura, em °C."""

    def __init__(self, codigo: str, nome: str, limite_maximo: float = 100.0):
        pass  # ← implemente aqui (chame super().__init__() + self.limite_maximo)

    def registrar_leitura(self, valor: float) -> None:
        """Sobrescreve para validar contra o limite máximo antes de registrar."""
        pass  # ← implemente aqui (valide, depois chame super().registrar_leitura(valor))

    def __str__(self):
        pass  # ← implemente aqui


class GestorEquipamentos:
    """Gerencia uma coleção de equipamentos — composição."""

    def __init__(self):
        pass  # ← implemente aqui (self._equipamentos = [])

    def adicionar(self, equipamento: Equipamento) -> None:
        """Adiciona um equipamento à coleção, evitando códigos duplicados."""
        pass  # ← implemente aqui

    def buscar(self, codigo: str) -> Equipamento:
        """Retorna o equipamento pelo código, ou lança ValueError se não existir."""
        pass  # ← implemente aqui

    def __len__(self):
        pass  # ← implemente aqui

    def __str__(self):
        pass  # ← implemente aqui
