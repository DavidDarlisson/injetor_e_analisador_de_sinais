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
from time import sleep


class Ir160_2(ProductBase):
    def get_title(self) -> str:
        return 'IR 160.2'

    def get_version(self) -> float:
        return 3.10

    def is_clear_info(self) -> bool:
        return False

    def run(self, test: TestService):

        test.arduino.resetar_variaveis(1.96)
        test.arduino.corrente_max(12)

        test.arduino  \
            .set('Ligando Direto') \
            .corrente_standby()

        corrente = test.arduino  \
            .set('Corrente Repouso') \
            .corrente_remoto(1.5, 0.118, 0.222, 400, 400) 
            #.corrente_remoto(1.5, 0.118, 0.200, 400, 400)  # ind smd
           # .corrente_remoto(1.5, 0.134, 0.222, 400, 400)  # ind pth

        with test.dc as dc:

            # calcular valores da corrente
            of = (0.2 * corrente)
            on = (0.75 * corrente)

            # Altera saída remoto para DC - L
            dc.set('Remoto L').wait_change_remote(RemoteType.L, of, on)

            # Altera saída remoto para DC - R
            dc.set('Remoto R').wait_change_remote(RemoteType.R, of, on)

            # Validar voltagem do produto
            dc.set('Tensao Fonte').valid(CaptureType.FL, 8.7, 8, 10)

            # Altera saída remoto para FIO
            dc.set('Remoto Fio').wait_change_remote(RemoteType.FIO, of, on)

        with test.sound as sound:

            # Configurações sobre o tipo do produto
            sound.set_type(ProductType.FullBridge)

            # Tipo de saída de áudio da bancada para o produto
            sound.set_output(Output.FIO)

            # Tipos de saída de áudio do produto para a bancada
            sound.set_channels(Channel.FL, Channel.RL)

            # Impedância do produto
            sound.set_charge(Charge.Ohm2)

            # Mudar rele para alta
            sound.set_source(Source.High)

            # Setar sinal áudio
            sound.set_signal(amplitude=-15.8, frequence=1000, mute=False)

            # Corrigir atraso de sinal
            sleep(0.5)
            #
            with sound.set('Sinal Referencia') \
                    .wait_valid(10.7, 15, 15, sleep=.6) as base:

                #
                base.set('Sinal Diferenca') \
                    .max_difference(1.1)

                #
                sound.set('Protecao Saida') \
                    .short(Short.Front, 3.0, 6.0, rewire=2)

                #
                sound.set_signal(frequence=20000)
                base.set('Sinal Resp. Superior') \
                    .valid(-3.0, 12, 20)

                #
                sound.set_signal(frequence=14)
                base.set('Sinal Resp. Inferior') \
                    .valid(-3.0, 12, 15)

        test.example(image='testing/base/etiqueta-1.png')
