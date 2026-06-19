from app.product.base import ProductBase
from app.product.base import TestService
from app.product.base import Output

class Stt42tremor(ProductBase):
    def get_title(self) -> str:
        return 'SST42TREMOR'

    def get_version(self) -> float:
        return 1.00

    def run(self, test: TestService):
        #
        test.arduino.resetar_variaveis()
        test.arduino.corrente_max(0.8)

        test.arduino.set_alimentacao(14.4)
        
        # sinal alto para teste do limiter no maximo (ajustado para -29.5dB)
        test.sound.set_signal(frequence=1000, amplitude=-29.5, mute=False) 
        test.sound.set_output(Output.RCA)

        test.arduino  \
            .set('Ligando Direto') \
            .corrente_standby()

        test.arduino  \
            .set('Corrente Repouso') \
            .corrente_remoto(0.8, 0.250, 0.300, 1100, 200)
        
        # teste do RCA
        test.wait_confirm('RCA ok?', security=False)

        # teste da entrada fio
        test.wait_confirm('Pulso FIO ok?', security=False)


        test.wait_confirm('Teste OK?', security=False)

        test.sound.set_signal(mute=True) 

