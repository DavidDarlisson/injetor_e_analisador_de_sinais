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


class Ir400_1_bass(ProductBase):
    def get_title(self) -> str:
        return 'IR 400.1_bass'

    def get_version(self) -> float:
        return 1.32

    def run(self, test: TestService):

        #control_output.set_output(Output.RCA)

        test.arduino.resetar_variaveis(0.53)
        test.arduino.corrente_max(45)

        test.arduino  \
            .set('Ligando Direto') \
            .corrente_standby()

        corrente = test.arduino  \
            .set('Corrente Repouso') \
            .corrente_remoto(4.0, 0.410, 0.550, 1000, 1000)

        # Alimentação do produto
        test.arduino.set_alimentacao(13.0)

        with test.dc as dc:

            # calcular valores da corrente
            #c_of = (0.1 * corrente)
            #c_on = (0.75 * corrente)

            c_of = 0.07
            c_on = 0.275

            # Altera saída remoto para DC - L
            dc.set('Remoto L').wait_change_remote(RemoteType.L, c_of, c_on)

            # Altera saída remoto para DC - R
            dc.set('Remoto R').wait_change_remote(RemoteType.R, c_of, c_on)

            # Validar voltagem do produto
            dc.set('Tensao Fonte').valid(CaptureType.FL, 21.5, 6, 6)

            # Altera saída remoto para FIO
            dc.wait_change_remote(RemoteType.FIO, c_of, c_on)

        with test.sound as sound:

            # Configurações sobre o tipo do produto
            sound.set_type(ProductType.FullBridge)

            # Tipo de saída de áudio da bancada para o produto
            sound.set_output(Output.RCA)

            # Tipos de saída de áudio do produto para a bancada
            sound.set_channels(Channel.FL)

            # Impedância do produto
            sound.set_charge(Charge.Ohm2)

            # Mudar rele para alta
            sound.set_source(Source.High)

            # 
            test.wait_confirm('P1 e P3 Aberto')

            sound.set_output(Output.FIO)
            # Setar sinal áudio
            sound.set_signal(amplitude=-20.0, frequence=120, mute=False)

            sound.set_output(Output.L).set('Sinal L').valid(7, 15, 20)
            sound.set_output(Output.R).set('Sinal R').valid(7, 15, 20)

           # Tipo de saída de áudio da bancada para o produto
            sound.set_output(Output.RCA)
            sound.set_signal(amplitude=-24.6, frequence=120, mute=False)
            #
            with sound.set('Sinal Referencia').wait_valid(10, 16, 22) as base:
                
                # Avaliar sinal e testar level
                test.confirm('Sinal e Level ok?')
                
                # Teste de curto
                sound.set('Protecao Saida').short(Short.FL, time_on=1.0)

                # Tensão esperada 7.07v (-3dB)
                sound.set_signal(frequence = 273)
                base.set('LPF Superior').valid(-3.0, 20, 26)

                # Tensão esperada 7.07v (-3dB em 5Hz)
                sound.set_signal(frequence = 5)
                base.set('HPF Inferior').valid(-3.0, 20, 36)

                # confirmação para iniciar teste de HPF superior
                test.wait_confirm('Abrir P2')

                # Tensão esperada 7.07v (-3dB)
                sound.set_signal(frequence = 35)
                base.set('HPF Superior').valid(-3.0, 20, 26)


                #
                test.wait_confirm('Fechar P2 e P3')

                # Tensão esperada 7.07v (-3dB)
                sound.set_signal(frequence = 35)
                base.set('LPF Inferior').valid(-3.0, 20, 26)

                #
                sound.set_signal(mute=True)
                test.wait_confirm('Abrir P3 e P4')
                sound.set_signal(mute=False)

                # Bass Boost 35Hz
                sound.set_signal(frequence = 35)
                base.set('Bass Inferior').valid(+8.0, 15, 22)
                sound.set_signal(mute=True)

                test.wait_confirm('Abrir P5')
                sound.set_signal(mute=False)

                # Bass Boost 60Hz
                sound.set_signal(frequence = 60)
                base.set('Bass superior').valid(+8.0, 15, 22)
                sound.set_signal(mute=True)
