from app.product.base import ProductBase
from app.product.base import TestService


class UltraBatCap(ProductBase):
    def get_title(self) -> str:
        return 'ULTRABATCAP'

    def get_version(self) -> float:
        return 0.01

    def run(self, test: TestService):
        #
        test.arduino.resetar_variaveis()
        test.arduino.corrente_max(5.0)

        test.arduino.set_alimentacao(13.2,True)

        test.arduino  \
            .set('Corrente Inicial') \
            .corrente_remoto(6.0, 0.5, 5.0, 1800, 200)

         #Desligo remoto Borne
        test.dc.set("Deslig. REM borne").remote_borne_on_off(False)

        test.wait_confirm("Ligue pelo Botao") 

        test.wait_confirm("Tensao BORNE ok?") 

        test.arduino.set_alimentacao(0.0,True)