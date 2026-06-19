from app.product.base import ProductBase
from app.product.base import TestService
from app.product.base import RemoteType
from app.product.base import CaptureType
from app.product.base import ProductType
from app.product.base import Output
from app.product.base import Channel
from app.product.base import Charge
from app.product.base import Source
from app.product.base import Short
from app.product.base import Bridge
from app.common.sound import control_output


class Ir160_2RCA(ProductBase):
    def get_title(self) -> str:
        return 'IR 160.2 RCA'

    def get_version(self) -> float:
        return 3.12

    def is_clear_info(self) -> bool:
        return False

    def run(self, test: TestService):

        # Quando desligado RCA produto dá corrente alta
        control_output.set_output(Output.RCA)

        test.arduino.resetar_variaveis(1.96)
        test.arduino.corrente_max(12.0)

        test.arduino  \
            .set('Ligando Direto') \
            .corrente_standby()

        test.arduino  \
            .set('Corrente Repouso') \
            .corrente_remoto(1, 0.104, 0.192, 400, 550)

        with test.dc as dc:

            # Validar voltagem do produto
            dc.set('Tensao Fonte').valid(CaptureType.FL, 8.7, 8, 8)

        with test.sound as sound:

            # Configurações sobre o tipo do produto
            sound.set_type(ProductType.FullBridge)

            # Tipo de saída de áudio da bancada para o produto
            sound.set_output(Output.RCA)

            # Tipos de saída de áudio do produto para a bancada
            sound.set_channels(Channel.FL, Channel.RL)

            # Impedância do produto
            sound.set_charge(Charge.Ohm2)

            # Mudar rele para alta
            sound.set_source(Source.High)

            # Setar sinal áudio
            sound.set_signal(amplitude=-15.0, frequence=1000, mute=False)

            #
            test.example('testing/ir-160-2-rca/Sinal_Resp_Potencia.jpg')
            with sound.set('Sinal Resp. Potencia').wait_valid(10, 12, 12, sleep=.8) as base:

                # Verificar diferença entre canais
                base.set('Sinal Diferenca').max_difference(1.1)

                # Teste de curto
                sound.set('Protecao Saida').short(Short.FL, 3.0, 6.5, rewire=2)

                #
                sound.set_signal(frequence=20000)
                test.example('testing/ir-160-2-rca/Sinal_Resp_Superior.jpg')
                base.set('Sinal Resp. Superior').valid(-3.0, 12, 25)

                #
                sound.set_signal(frequence=12)
                test.example('testing/ir-160-2-rca/Sinal_Resp_Inferior.jpg')
                base.set('Sinal Resp. Inferior').valid(-3.0, 12, 12)

            # # teste de nivel zero    
            # sound.set_signal(amplitude=-19.0, frequence=1000, mute=False)
            # #test.wait_confirm('TESTE POTENCIOMETRO')
            # with sound.set('Verif Nivel Zero').valid(0.1, 99, 100, timeout=50, sleep=.5) as tstpot:
            #     #tstpot.set('Sinal Diferenca').max_difference(1.1)
            #     tstpot.wait_confirm('POT no maximo!')



        test.example(image='testing/base/etiqueta-1.png')
