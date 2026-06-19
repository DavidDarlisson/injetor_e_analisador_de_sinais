from app.product.base import ProductBase
from app.product.base import TestService


class GainControlVoltimeter(ProductBase):
    def get_title(self) -> str:
        return 'GAINCONTROLVOLTIMETER'

    def get_version(self) -> float:
        return 1.10

    def run(self, test: TestService):
        #
        test.arduino.resetar_variaveis(0.025)
        test.arduino.corrente_max(0.250)

        # Alimenta produto
        test.arduino.set_alimentacao(16.5)

        # Aguardar teste
        test.wait_confirm('Sinal OK?')

        # Desligar fonte alimentação
        test.arduino.set_alimentacao(13.2, status=False)
